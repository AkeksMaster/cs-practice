from pathlib import Path
from load_data import load_data, save_csv
from analysis import (total_population, population_by_district,
                      foundation_periods, period_label, population,
                      foundation_year)
from numpy_part import numpy_results
from graphs import save_graphs


def main():
    folder = Path(__file__).resolve().parent.parent
    rows = load_data(folder / "data/source.csv")
    if len(rows) < 100:
        print("Ошибка: меньше 100 записей")
        return

    districts = population_by_district(rows)
    periods = foundation_periods(rows)
    top = sorted(rows, key=population, reverse=True)
    oldest = min(rows, key=foundation_year)
    district = max(districts, key=districts.get)
    period = max(periods, key=periods.get)
    total = total_population(rows)
    numbers = numpy_results(rows)

    answers = [
        f"Городов в CSV: {len(rows)}",
        f"Суммарное население по справочнику: {total}",
        f"Самый крупный город: {top[0]['city']} ({top[0]['population']})",
        f"Округ-лидер: {district} ({districts[district]})",
        f"Самый частый период основания: {period_label(period)} ({periods[period]} городов)",
        f"Самый ранний год основания: {oldest['city']} ({oldest['foundation_year']})",
        f"Разница Москва и Санкт-Петербург: {top[0]['population'] - top[1]['population']}",
        f"Среднее население города: {numbers['mean']:.2f}",
        f"Коэффициент корреляции возраста и населения: {numbers['correlation']:.3f}",
        "",
        "Население по округам:",
    ]
    for name in sorted(districts, key=districts.get, reverse=True):
        answers.append(f"{name}: {districts[name]}")

    answers.extend([
        "", "NumPy:",
        f"Форма массива населения: {numbers['shape']}",
        f"Среднее население: {numbers['mean']:.2f}",
        f"Максимальное население: {numbers['maximum']}",
        f"Городов выше среднего: {numbers['above_average']}",
        f"Форма таблицы [население, год основания]: {numbers['table_shape']}",
        f"Первые 3 строки: {numbers['table_slice']}",
    ])

    (folder / "results").mkdir(exist_ok=True)
    (folder / "charts").mkdir(exist_ok=True)
    with open(folder / "results/answers.txt", "w", encoding="utf-8") as file:
        for line in answers:
            print(line)
            file.write(line + "\n")

    save_csv(rows, folder / "data/cities.csv")
    save_graphs(rows, districts, periods, folder / "charts")


if __name__ == "__main__":
    main()
