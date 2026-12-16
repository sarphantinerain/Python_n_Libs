from pathlib import Path

import pandas as pd
import numpy as np


def generate_sales_data(n=1000, seed=42):
    rng = np.random.default_rng(seed)

    регионы = ['Москва', 'СПб', 'Казань', 'Екатеринбург', 'Новосибирск']
    категории = ['Электроника', 'Одежда', 'Продукты', 'Книги', 'Спорт']
    месяцы = pd.date_range('2024-01-01', periods=12, freq='MS')

    данные = []
    for i in range(n):
        регион = rng.choice(регионы)
        категория = rng.choice(категории)
        дата = rng.choice(месяцы)
        сумма = max(0, rng.normal(5000, 3000))
        количество = int(rng.integers(1, 20))

        if rng.random() < 0.05:
            сумма = np.nan
        if rng.random() < 0.03:
            категория = None

        данные.append({
            'дата': дата,
            'регион': регион,
            'категория': категория,
            'сумма': сумма,
            'количество': количество,
            'id_заказа': f'ORD-{i:05d}'
        })

    df = pd.DataFrame(данные)

    дубликаты = df.sample(n=min(20, len(df)), random_state=seed)
    df = pd.concat([df, дубликаты], ignore_index=True)

    return df


def clean_data(df):
    clean = df.drop_duplicates().dropna(subset=["категория"]).copy()
    regional_means = clean.groupby("регион")["сумма"].transform("mean")
    clean["сумма"] = clean["сумма"].fillna(regional_means).astype("float32")
    clean["дата"] = pd.to_datetime(clean["дата"])
    clean["категория"] = clean["категория"].astype("category")
    return clean


def analyze_sales(df):
    regional = df.groupby("регион").agg(
        сумма_продаж=("сумма", "sum"), средний_чек=("сумма", "mean")
    )
    regional_categories = df.groupby(["регион", "категория"], observed=True).agg(
        сумма_продаж=("сумма", "sum")
    )
    return regional, regional_categories


def create_pivot(df):
    return df.pivot_table(index="регион", columns="категория", values="сумма",
                          aggfunc="sum", margins=True, margins_name="Итого", observed=True,
                          fill_value=0)


def visualize_sales(grouped, pivot, save_path='lab08_sales.png'):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import seaborn as sns

    fig, (bar, heatmap) = plt.subplots(1, 2, figsize=(15, 6), layout="constrained")
    grouped["сумма_продаж"].plot.bar(ax=bar, color="steelblue", rot=25)
    bar.set(title="Продажи по регионам", xlabel="Регион", ylabel="Продажи, руб.")
    detail = pivot.drop(index="Итого", columns="Итого", errors="ignore")
    sns.heatmap(detail, cmap="Blues", annot=True, fmt=".0f", ax=heatmap)
    heatmap.set(title="Продажи по категориям и регионам", xlabel="Категория", ylabel="Регион")
    fig.savefig(save_path, dpi=150)
    plt.close(fig)


def main():
    df = generate_sales_data()
    print(f"Исходные данные: {df.shape[0]} строк, {df.shape[1]} столбцов")
    print(f"Пропуски:\n{df.isnull().sum()}")

    df_clean = clean_data(df)
    print(f"\nПосле очистки: {df_clean.shape[0]} строк")
    print(f"Типы данных:\n{df_clean.dtypes}")

    grouped_region, grouped_full = analyze_sales(df_clean)
    print(f"\nПродажи по регионам:\n{grouped_region}")

    pivot = create_pivot(df_clean)
    print(f"\nСводная таблица:\n{pivot}")

    visualize_sales(grouped_region, pivot, Path(__file__).with_name("lab08_sales.png"))

    df_clean.to_csv(Path(__file__).with_name('lab08_cleaned_sales.csv'), index=False, encoding='utf-8-sig')
    print("\nРезультаты сохранены: lab08_cleaned_sales.csv, lab08_sales.png")


if __name__ == '__main__':
    main()
