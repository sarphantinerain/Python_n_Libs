from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns


def _save_figure(fig, path):
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def generate_salary_data(n=500, seed=42):
    rng = np.random.default_rng(seed)

    departments = np.array(['IT', 'Финансы', 'Маркетинг', 'HR', 'Продажи'])
    dept_probs = [0.3, 0.2, 0.2, 0.15, 0.15]

    base_salaries = {'IT': 95, 'Финансы': 80, 'Маркетинг': 70, 'HR': 65, 'Продажи': 60}

    dept_indices = rng.choice(len(departments), size=n, p=dept_probs)
    dept_names = departments[dept_indices]

    experience = rng.exponential(scale=5, size=n).clip(0, 30)

    education = rng.choice([1, 2, 3, 4], size=n, p=[0.1, 0.4, 0.35, 0.15])

    salary = np.array([
        base_salaries[d] + exp * 3.5 + edu * 8 + rng.normal(0, 15)
        for d, exp, edu in zip(dept_names, experience, education)
    ])
    salary = np.maximum(salary, 20)

    return departments, dept_names, experience, education, salary


def compute_statistics(salary):
    q1, q3 = np.percentile(salary, [25, 75])
    return {"mean": np.mean(salary), "median": np.median(salary), "std": np.std(salary),
            "min": np.min(salary), "max": np.max(salary), "q1": q1, "q3": q3, "iqr": q3 - q1}


def compute_correlation_matrix(experience, education, salary):
    return np.corrcoef([experience, education, salary])


def create_histogram(salary, save_path='lab07_hist.png'):
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(salary, bins=30, color="steelblue", edgecolor="white")
    ax.set(title="Распределение зарплат", xlabel="Зарплата, тыс. руб.", ylabel="Число сотрудников")
    _save_figure(fig, save_path)


def create_boxplot_by_department(dept_names, salary, save_path='lab07_boxplot.png'):
    dept_names, salary = np.asarray(dept_names), np.asarray(salary)
    labels = np.unique(dept_names)
    fig, ax = plt.subplots(figsize=(9, 5))
    plot = ax.boxplot([salary[dept_names == label] for label in labels], patch_artist=True)
    ax.set_xticks(range(1, len(labels) + 1), labels)
    ax.legend([plot["medians"][0]], ["Медиана"])
    ax.set(title="Распределение зарплат по отделам", xlabel="Отдел", ylabel="Зарплата, тыс. руб.")
    _save_figure(fig, save_path)


def create_violin_plot(dept_names, salary, save_path='lab07_violin.png'):
    with sns.axes_style("whitegrid"):
        fig, ax = plt.subplots(figsize=(9, 5))
        sns.violinplot(x=np.asarray(dept_names), y=np.asarray(salary), cut=0, ax=ax)
        ax.set(title="Плотность распределения зарплат по отделам", xlabel="Отдел",
               ylabel="Зарплата, тыс. руб.")
        _save_figure(fig, save_path)


def create_scatter_regression(experience, salary, save_path='lab07_scatter.png'):
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.regplot(x=experience, y=salary, ci=None, scatter_kws={"alpha": 0.4},
                line_kws={"color": "firebrick"}, ax=ax)
    ax.set(title="Зарплата и стаж", xlabel="Стаж, лет", ylabel="Зарплата, тыс. руб.")
    _save_figure(fig, save_path)


def main():
    departments, dept_names, experience, education, salary = generate_salary_data()

    stats = compute_statistics(salary)
    print("=== Описательная статистика ===")
    if stats:
        for key, value in stats.items():
            print(f"  {key}: {value:.2f}")

    corr_matrix = compute_correlation_matrix(experience, education, salary)
    print("\n=== Корреляционная матрица ===")
    if corr_matrix is not None:
        print(corr_matrix)

    create_histogram(salary, Path(__file__).with_name("lab07_hist.png"))
    create_boxplot_by_department(dept_names, salary, Path(__file__).with_name("lab07_boxplot.png"))
    create_violin_plot(dept_names, salary, Path(__file__).with_name("lab07_violin.png"))
    create_scatter_regression(experience, salary, Path(__file__).with_name("lab07_scatter.png"))

    print("\nГрафики сохранены в файлы lab07_*.png")


if __name__ == '__main__':
    main()
