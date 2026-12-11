import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from analysis import population, period_label, city_age


def save_graphs(rows, districts, periods, folder):
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams["font.family"] = "DejaVu Sans"
    plt.rcParams["axes.spines.top"] = False
    plt.rcParams["axes.spines.right"] = False

    # 1. Десять крупнейших городов.
    top = sorted(rows, key=population, reverse=True)[:10]
    names = []
    values = []
    for row in top:
        names.append(row["city"])
        values.append(row["population"] / 1000000)

    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(names, values, color=["#ef8354"] + ["#397e91"] * 9)
    ax.invert_yaxis()
    ax.bar_label(bars, fmt="%.2f", padding=5)
    ax.set_xlim(0, max(values) * 1.17)
    ax.set_title("10 крупнейших городов", loc="left", fontsize=17)
    ax.set_xlabel("Население, млн человек")
    fig.tight_layout()
    fig.savefig(folder / "01_top_cities.png", dpi=180)
    plt.close(fig)

    # 2. Сколько городов основано в разные периоды.
    labels = []
    counts = []
    for p in sorted(periods):
        labels.append(period_label(p))
        counts.append(periods[p])

    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(labels, counts, marker="o", linewidth=2.5, color="#7357a3")
    ax.fill_between(labels, counts, alpha=0.16, color="#7357a3")
    ax.set_ylim(bottom=0)
    ax.set_title("Когда были основаны города?", loc="left", fontsize=17)
    ax.set_ylabel("Количество городов")
    ax.tick_params(axis="x", rotation=40)
    fig.tight_layout()
    fig.savefig(folder / "02_foundation.png", dpi=180)
    plt.close(fig)

    # 3. Доли населения по округам.
    names = list(districts)
    values = list(districts.values())
    colors = ["#397e91", "#7357a3", "#ef8354", "#e7b45b",
              "#60a78d", "#8ba6cb", "#b981a0", "#8a949e"]
    fig, ax = plt.subplots(figsize=(10, 6))
    wedges, _, _ = ax.pie(values, colors=colors, startangle=90,
                          autopct="%1.0f%%", pctdistance=0.8,
                          wedgeprops={"width": 0.43, "edgecolor": "white"})
    ax.legend(wedges, names, loc="center left", bbox_to_anchor=(0.95, 0.5))
    ax.text(0, 0, str(len(rows)) + "\nгородов", ha="center", va="center",
            fontsize=18, fontweight="bold")
    ax.set_title("Население городов по округам", loc="left", fontsize=17)
    fig.tight_layout()
    fig.savefig(folder / "03_districts.png", dpi=180)
    plt.close(fig)

    # 4. Возраст и население; логарифмическая шкала для видимости малых городов.
    ages = []
    people = []
    for row in rows:
        ages.append(city_age(row["foundation_year"]))
        people.append(row["population"])

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(ages, people, alpha=0.38, s=22, color="#397e91", edgecolors="none")
    for row in top[:3]:
        x = city_age(row["foundation_year"])
        y = row["population"]
        ax.scatter(x, y, color="#ef8354", s=45)
        ax.annotate(row["city"], (x, y), xytext=(6, 5),
                    textcoords="offset points", fontsize=9)
    ax.set_yscale("log")
    ax.set_title("Старые города обязательно крупнее?", loc="left", fontsize=17)
    ax.set_xlabel("Возраст города, лет (на 2026 год)")
    ax.set_ylabel("Население, человек (лог. шкала)")
    fig.tight_layout()
    fig.savefig(folder / "04_age_population.png", dpi=180)
    plt.close(fig)
