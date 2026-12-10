import matplotlib.pyplot as plt


def save_graphs(rows, categories, months):
    # 1. Линия: выручка по месяцам.
    month_names = sorted(months)
    month_values = []
    for month in month_names:
        month_values.append(months[month])

    fig, ax = plt.subplots()
    ax.plot(month_names, month_values, marker="o")
    ax.set_title("Выручка по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Выручка, у. е.")
    fig.tight_layout()
    fig.savefig("charts/01_months.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбцы: выручка по категориям.
    names = list(categories)
    amounts = list(categories.values())
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(names, amounts)
    ax.set_ylim(bottom=0)
    ax.set_title("Выручка по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка, у. е.")
    ax.tick_params(axis="x", labelrotation=25)
    fig.tight_layout()
    fig.savefig("charts/02_categories.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма: распределение цен товаров.
    prices = []
    for row in rows:
        prices.append(row["price"])

    fig, ax = plt.subplots()
    ax.hist(prices, bins=12)
    ax.set_title("Распределение цен товаров")
    ax.set_xlabel("Цена товара, у. е.")
    ax.set_ylabel("Количество покупок")
    fig.tight_layout()
    fig.savefig("charts/03_prices.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Точечный график: цена и выручка покупки.
    revenue = []
    for row in rows:
        revenue.append(row["revenue"])

    fig, ax = plt.subplots()
    ax.scatter(prices, revenue, alpha=0.5)
    ax.set_title("Цена товара и выручка покупки")
    ax.set_xlabel("Цена товара, у. е.")
    ax.set_ylabel("Выручка покупки, у. е.")
    fig.tight_layout()
    fig.savefig("charts/04_scatter.png", dpi=160, bbox_inches="tight")
    plt.close(fig)
