"""Лабораторная работа 01, вариант А. Конвертер единиц измерения."""

from math import isfinite


# Коэффициенты показывают, сколько метров или килограммов в единице.
METERS = {"m": 1, "km": 1000, "cm": 0.01, "mm": 0.001}
KILOGRAMS = {"kg": 1, "g": 0.001, "mg": 0.000001, "lb": 0.45359237}


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Переводит температуру через градусы Цельсия."""
    source = from_unit.strip().upper()
    target = to_unit.strip().upper()
    if source not in ("C", "F", "K") or target not in ("C", "F", "K"):
        raise ValueError("Укажите C, F или K.")
    if source == target:
        return value

    celsius = value
    if source == "F":
        celsius = (value - 32) * 5 / 9
    elif source == "K":
        celsius = value - 273.15

    if target == "F":
        return celsius * 9 / 5 + 32
    if target == "K":
        return celsius + 273.15
    return celsius


def convert_units(value, from_unit, to_unit, factors):
    """Переводит величину через базовую единицу."""
    source = from_unit.strip().lower()
    target = to_unit.strip().lower()
    if source not in factors or target not in factors:
        raise ValueError(f"Допустимые единицы — {', '.join(factors)}.")
    return value * (factors[source] / factors[target])


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, METERS)


def convert_weight(value: float, from_unit: str, to_unit: str) -> float:
    return convert_units(value, from_unit, to_unit, KILOGRAMS)


def format_conversion(
    value: float, from_unit: str, result: float, to_unit: str
) -> str:
    return f"{value:.12g} {from_unit} = {result:.12g} {to_unit}"


def main():
    print("Конвертер единиц измерения")
    while True:
        print("\n1. Температура (C, F, K)\n2. Длина (m, km, cm, mm)")
        print("3. Вес (kg, g, mg, lb)\n0. Выход")
        match input("Выберите пункт меню: ").strip():
            case "1":
                convert = convert_temperature
            case "2":
                convert = convert_length
            case "3":
                convert = convert_weight
            case "0":
                return
            case _:
                print("Введите число от 0 до 3.")
                continue

        try:
            value = float(input("Значение: ").replace(",", "."))
            if not isfinite(value):
                raise ValueError
        except ValueError:
            print("Введите конечное число.")
            continue

        source = input("Из какой единицы: ").strip()
        target = input("В какую единицу: ").strip()
        try:
            result = convert(value, source, target)
            print(format_conversion(value, source, result, target))
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
