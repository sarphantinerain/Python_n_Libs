"""Лабораторная работа 02, вариант А. Обработка текста."""

import json
from functools import wraps
from pathlib import Path
from string import ascii_lowercase
from time import perf_counter


ALPHABETS = (ascii_lowercase, "абвгдеёжзийклмнопрстуфхцчшщъыьэюя")


def timer(func):
    """Измеряет время вызова, сохраняя имя и результат функции."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = perf_counter() - start
            print(f"{func.__name__} — {elapsed:.6f} с")

    return wrapper


@timer
def text_statistics(text: str, **options) -> dict:
    """Считает слова по пробельным разделителям и учитывает регистр
    при подсчёте разных слов. ignore_spaces исключает обычные пробелы.
    """
    words = text.split()
    if not options.get("case_sensitive", True):
        words = [word.casefold() for word in words]
    characters = len(text)
    if options.get("ignore_spaces", False):
        characters -= text.count(" ")
    return {
        "words": len(words),
        "unique_words": len(set(words)),
        "characters": characters,
        "lines": len(text.splitlines()),
    }


@timer
def caesar_cipher(text: str, shift: int, decrypt: bool = False) -> str:
    """Сдвигает русские и английские буквы с сохранением регистра."""
    if decrypt:
        shift = -shift
    table = {}
    for alphabet in ALPHABETS:
        offset = shift % len(alphabet)
        shifted = alphabet[offset:] + alphabet[:offset]
        table.update(str.maketrans(alphabet, shifted))
        table.update(str.maketrans(alphabet.upper(), shifted.upper()))
    return text.translate(table)


@timer
def batch_replace(text: str, replacements: list[tuple[str, str]]) -> str:
    """Применяет замены в порядке их перечисления."""
    for old, new in replacements:
        text = text.replace(old, new)
    return text


def process_file(
    input_path: str, output_path: str, operation: str, **kwargs
) -> None:
    """Обрабатывает UTF-8 файл и сохраняет статистику в JSON или текст."""
    text = Path(input_path).read_text(encoding="utf-8")
    match operation:
        case "stats":
            stats = text_statistics(text, **kwargs)
            result = json.dumps(stats, ensure_ascii=False, indent=4)
        case "cipher":
            result = caesar_cipher(text, **kwargs)
        case "replace":
            result = batch_replace(text, **kwargs)
        case _:
            raise ValueError(f"Неизвестная операция — {operation}")
    Path(output_path).write_text(result, encoding="utf-8")


def main():
    text = "Привет, Python!\nPython и python"
    print("Исходный текст", text, sep="\n")
    print(text_statistics(text, case_sensitive=False, ignore_spaces=True))
    encrypted = caesar_cipher(text, 3)
    print("После сдвига", encrypted, sep="\n")
    print("После расшифровки", caesar_cipher(encrypted, 3, True), sep="\n")
    changes = [("Привет", "Здравствуй"), ("python", "Питон")]
    print("После замен", batch_replace(text, changes), sep="\n")


if __name__ == "__main__":
    main()
