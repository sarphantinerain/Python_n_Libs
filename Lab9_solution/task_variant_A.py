import re
from bs4 import BeautifulSoup


DEMO_HTML = '''
<!DOCTYPE html>
<html lang="ru">
<head><title>Новости технологий</title></head>
<body>
<header><h1>Новости технологий</h1></header>
<main class="news-feed">

    <article class="news-item">
        <h2 class="news-title">Python 3.14 увеличил скорость научных вычислений на 25%</h2>
        <p class="news-date">2025-06-01</p>
        <p class="news-meta">Автор: Иванов И.И., email: ivanov@technews.ru</p>
        <p class="news-description">Бета-версия показывает впечатляющие результаты в области ML.</p>
        <a href="/news/python-3-14">Подробнее</a>
    </article>

    <article class="news-item">
        <h2 class="news-title">pandas 2.3: оптимизация памяти на 40%</h2>
        <p class="news-date">2025-05-20</p>
        <p class="news-meta">Автор: Петрова А.С., email: petrova@technews.ru</p>
        <p class="news-description">Copy-on-Write стал стандартом, экономия достигает 150 МБ.</p>
        <a href="/news/pandas-2-3">Подробнее</a>
    </article>

    <article class="news-item">
        <h2 class="news-title">AI-модели экономят компаниям до 500 млн рублей в год</h2>
        <p class="news-date">2025-05-15</p>
        <p class="news-meta">Автор: Сидоров Н.В., email: sidorov@technews.ru</p>
        <p class="news-description">Внедрение ИИ в производственные процессы приносит результаты.</p>
        <a href="/news/ai-savings">Подробнее</a>
    </article>

    <article class="news-item">
        <h2 class="news-title">Вышел новый релиз scikit-learn 3.0: в 2.5 раза быстрее</h2>
        <p class="news-date">2025-04-28</p>
        <p class="news-meta">Автор: Козлов Д.Д., email: kozlov@technews.ru</p>
        <p class="news-description">Значительное улучшение производительности алгоритмов.</p>
        <a href="/news/sklearn-3">Подробнее</a>
    </article>

    <article class="news-item">
        <h2 class="news-title">Банки России внедряют беспилотное ML-кредитование</h2>
        <p class="news-date">2025-04-10</p>
        <p class="news-meta">Автор: Смирнов П.П., email: smirnov@fintech.ru</p>
        <p class="news-description">Объём кредитов оценивается в 3.2 трлн рублей.</p>
        <a href="/news/ai-credit">Подробнее</a>
    </article>

</main>
<footer>© 2025 Новости технологий</footer>
</body>
</html>
'''


def parse_news(html_text):
    soup = BeautifulSoup(html_text, "html.parser")
    selectors = {"title": "h2.news-title", "date": "p.news-date",
                 "description": "p.news-description", "author": "p.news-meta"}
    news = []
    for article in soup.select("article.news-item"):
        item = {}
        for key, selector in selectors.items():
            element = article.select_one(selector)
            item[key] = element.get_text(" ", strip=True) if element else ""
        link = article.select_one("a[href]")
        item["url"] = link["href"] if link else ""
        news.append(item)
    return news


def extract_emails(text):
    import re

    return re.findall(r"(?<![\w.+-])[\w.+-]+@(?:[\w-]+\.)+[A-Za-z]{2,}\b", text)


def extract_dates(text):
    import re

    return re.findall(r"\b\d{4}-\d{2}-\d{2}\b", text)


def extract_numbers(text):
    import re

    return re.findall(r"(?<![\w.,])[-+]?\d+(?:[.,]\d+)?(?:\s*%|\s+(?:тыс|млрд|млн|трлн|МБ|ГБ|руб)\b)?", text, re.IGNORECASE)


def save_results(news, filename='lab09_news.csv'):
    import csv

    with open(filename, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["title", "date", "url", "description", "author"])
        writer.writeheader()
        writer.writerows(news)


def main():
    from pathlib import Path

    print("=== Парсинг новостей ===")
    news = parse_news(DEMO_HTML)
    if news:
        print(f"Найдено новостей: {len(news)}")
        for item in news:
            print(f"  {item['date']} — {item['title']}")

        save_results(news, Path(__file__).with_name("lab09_news.csv"))
        print(f"\nРезультаты сохранены в lab09_news.csv")
    else:
        print("Не удалось извлечь новости")

    print("\n=== Регулярные выражения ===")
    text = " ".join(f"{n['title']} {n['description']} {n['author']} {n['date']}" for n in news)

    emails = extract_emails(text)
    print(f"Email-адреса: {emails}")

    dates = extract_dates(text)
    print(f"Даты: {dates}")

    numbers = extract_numbers(text)
    print(f"Числа: {numbers}")


if __name__ == '__main__':
    main()
