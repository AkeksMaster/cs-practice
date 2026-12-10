from load_data import load_data
from analysis import total_revenue, revenue_by, largest_group, average_purchase
from numpy_part import numpy_results
from graphs import save_graphs


def money(number):
    return f"{number:.2f} у. е."


def main():
    rows = load_data("data/source.csv")
    if len(rows) < 100:
        print("Ошибка: в CSV меньше 100 записей")
        return

    categories = revenue_by(rows, "category")
    cities = revenue_by(rows, "city")
    months = revenue_by(rows, "month")

    top_category, category_amount = largest_group(categories)
    top_city, city_amount = largest_group(cities)
    top_month, month_amount = largest_group(months)
    total = total_revenue(rows)
    average = average_purchase(rows)
    difference = cities["Yangon"] - cities["Mandalay"]
    numbers = numpy_results(rows)

    answers = [
        "Строк в CSV: " + str(len(rows)),
        "Общая выручка: " + money(total),
        "Категория-лидер: " + top_category + " (" + money(category_amount) + ")",
        "Город-лидер: " + top_city + " (" + money(city_amount) + ")",
        "Месяц-лидер: " + top_month + " (" + money(month_amount) + ")",
        "Разница Yangon минус Mandalay: " + money(difference),
        "Средняя выручка с покупки: " + money(average),
        "",
        "Выручка по месяцам:",
    ]

    for month in sorted(months):
        answers.append(month + ": " + money(months[month]))

    answers.append("")
    answers.append("Выручка по городам:")
    for city in sorted(cities):
        answers.append(city + ": " + money(cities[city]))

    answers.append("")
    answers.append("NumPy:")
    answers.append("Форма массива цен: " + str(numbers["shape"]))
    answers.append("Средняя цена: " + money(numbers["mean"]))
    answers.append("Максимальная цена: " + money(numbers["maximum"]))
    answers.append("Цен выше среднего: " + str(numbers["above_average"]))
    answers.append("Форма таблицы [цена, количество]: " + str(numbers["table_shape"]))
    answers.append("Первые 3 строки и 2 столбца: " + str(numbers["table_slice"]))

    with open("results/answers.txt", "w", encoding="utf-8") as file:
        for line in answers:
            print(line)
            file.write(line + "\n")

    save_graphs(rows, categories, months)

    report = [
        "# Отчёт по анализу продаж супермаркета",
        "",
        "**Вопрос:** Какие категории, города и месяцы дают больше выручки?",
        "",
        "## Пять выводов",
        "1. Всего покупок: " + str(len(rows)) + ", общая выручка: " + money(total) + ".",
        "2. Категория-лидер: " + top_category + " — " + money(category_amount) + ".",
        "3. Самый доходный город: " + top_city + " — " + money(city_amount) + ".",
        "4. Лучший месяц: " + top_month + " — " + money(month_amount) + ".",
        "5. Средняя выручка с покупки: " + money(average) + ". Разница Yangon и Mandalay: " + money(difference) + ".",
        "",
        "## Ограничение данных",
        "В CSV только январь–март 2019 года и три города. Поэтому нельзя делать выводы обо всех годах и магазинах.",
        "",
        "## Метод",
        "Выручка рассчитана по каждой покупке: Unit price * Quantity (без налога).",
        "",
    ]
    with open("report.md", "w", encoding="utf-8") as file:
        for line in report:
            file.write(line + "\n")

    print("\nГотово: answers.txt, 4 графика и report.md")


if __name__ == "__main__":
    main()
