import asyncio
from dataclasses import dataclass



@dataclass
class DownloadResult:
    url: str
    content: str = ""
    status: int = 0
    error: str | None = None

    @property
    def is_success(self) -> bool:
        return self.status == 200 and self.error is None


async def fetch_one(
    url: str,
    semaphore: asyncio.Semaphore,
    delay: float = 0.1,
) -> DownloadResult:
    try:
        async with semaphore:
            await asyncio.sleep(delay)
            return DownloadResult(url, f"Данные для {url}", 200)
    except Exception as exc:
        return DownloadResult(url, error=str(exc))


async def download_all(
    urls: list[str],
    max_concurrency: int = 3,
    delay: float = 0.1,
) -> list[DownloadResult]:
    if max_concurrency < 1:
        raise ValueError("max_concurrency должен быть положительным")
    semaphore = asyncio.Semaphore(max_concurrency)
    tasks = [asyncio.create_task(fetch_one(url, semaphore, delay)) for url in urls]
    return await asyncio.gather(*tasks)


async def fetch_with_failure(
    url: str,
    semaphore: asyncio.Semaphore,
    fail_urls: set[str],
    delay: float = 0.1,
) -> DownloadResult:
    if url not in fail_urls:
        return await fetch_one(url, semaphore, delay)
    try:
        async with semaphore:
            await asyncio.sleep(delay)
            raise OSError(f"Ошибка загрузки {url}")
    except Exception as exc:
        return DownloadResult(url, error=str(exc))


async def download_with_errors(
    urls: list[str],
    fail_urls: set[str],
    max_concurrency: int = 3,
    delay: float = 0.1,
) -> list[DownloadResult]:
    if max_concurrency < 1:
        raise ValueError("max_concurrency должен быть положительным")
    semaphore = asyncio.Semaphore(max_concurrency)
    tasks = [asyncio.create_task(fetch_with_failure(url, semaphore, fail_urls, delay))
             for url in urls]
    return await asyncio.gather(*tasks)


async def stats(
    results: list[DownloadResult],
) -> tuple[int, int, list[str]]:
    errors = [result.url for result in results if not result.is_success]
    return len(results) - len(errors), len(errors), errors


if __name__ == "__main__":
    urls = [f"https://example.com/page{i}" for i in range(6)]

    async def main():
        results = await download_all(urls, max_concurrency=2)
        for r in results:
            print(f"{r.url}: status={r.status}, "
                  f"len={len(r.content)}, error={r.error}")
        s, e, errs = await stats(results)
        print(f"Успешно: {s}, Ошибок: {e}, Ошибки: {errs}")
        print(f"Общее время: {await _measure()}")

    async def _measure():
        import time
        start = time.monotonic()
        await download_all(urls, max_concurrency=2)
        return round(time.monotonic() - start, 2)

    asyncio.run(main())
