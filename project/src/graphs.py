import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from analysis import KINDS, group_by, mean_wait, late_count
from load_data import ROOT

BG, INK, SOFT, GRID = "#0c1b29", "#f7f2df", "#afc6cf", "#284050"
HOT, GOLD, WATER = "#ff8668", "#ffd379", "#4ce0c3"
COLORS = [HOT, GOLD, WATER]


def poster(number, title, lead, x, y):
    fig = plt.figure(figsize=(12, 7.5), facecolor=BG)
    ax = fig.add_axes([.107, .19, .835, .50], facecolor=BG)
    fig.text(.064, .922, "ЙЕЛЛОУСТОН    /    OLD FAITHFUL", color=WATER, size=11, weight="bold")
    fig.text(.94, .922, f"ПОЛЕВОЙ ЖУРНАЛ     {number:02}  /  04", ha="right", color=SOFT, size=10)
    fig.text(.061, .815, title, color=INK, size=27, weight="bold")
    fig.text(.064, .754, lead, color=SOFT, size=13)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=GRID, lw=.9)
    ax.tick_params(colors=SOFT, length=0, pad=9, labelsize=11)
    ax.set_xlabel(x, color=INK, size=12, labelpad=10)
    ax.set_ylabel(y, color=INK, size=12, labelpad=12)
    return fig, ax


def save(fig, name, note):
    fig.text(.064, .04, note, color=SOFT, size=10)
    folder = ROOT / "charts"
    folder.mkdir(exist_ok=True)
    fig.savefig(folder / name, dpi=180)
    plt.close(fig)


def timeline(rows):
    groups = group_by(rows, "block")
    x = sorted(groups)
    y = [mean_wait(groups[i]) for i in x]
    fig, ax = poster(1, "Ритм гейзера в 17 отрезках",
                     "Каждая точка объединяет 16 наблюдений. Соседние отрезки не пересекаются.",
                     "Номер отрезка по порядку в файле", "Средний интервал, мин")
    avg = mean_wait(rows)
    ax.set(xlim=(.65, 17.35), ylim=(66, 76), xticks=x)
    ax.axhline(avg, color=GOLD, ls=(0, (5, 5)), lw=1.4)
    ax.fill_between(x, y, 66, color=WATER, alpha=.08)
    ax.plot(x, y, color=WATER, lw=2.6, marker="o", ms=8, mec=BG, mew=2)
    for v, offset, c in [(max(y), .72, WATER), (min(y), -1.05, HOT)]:
        i = x[y.index(v)]
        ax.scatter(i, v, s=90, c=c, zorder=4)
        ax.text(i, v + offset, f"{v:.2f}", ha="center", color=c, weight="bold", size=13)
    ax.text(1, avg+.3, f"Среднее  {avg:.2f}", color=GOLD, size=11)
    save(fig, "01_rhythm.png", "Источник   /   R datasets · faithful      •      В файле нет дат. Номер отрезка показывает порядок записей.")


def bars(rows):
    groups = group_by(rows, "kind")
    y = [mean_wait(groups[k]) for k in KINDS]
    fig, ax = poster(2, "После длинного извержения времени больше",
                     f"Разница между крайними группами составляет {y[2]-y[0]:.1f} мин. Сравниваем средние интервалы.",
                     "Длительность извержения", "Средний интервал, мин")
    ax.set(ylim=(0, 94), xlim=(-.6, 2.6))
    ax.bar(range(3), y, color=COLORS, width=.6)
    ax.set_xticks(range(3), ["Короткое  •  < 2,5 мин", "Среднее  •  от 2,5 до < 3,5", "Длинное  •  ≥ 3,5 мин"])
    for i, k in enumerate(KINDS):
        ax.text(i, y[i]+3, f"{y[i]:.2f}", color=COLORS[i], ha="center", weight="bold", size=16)
        ax.text(i, 6, f"n = {len(groups[k])}", ha="center", color=BG, weight="bold", size=12)
    save(fig, "02_duration.png", "Границы групп выбраны для исследования. В средней группе всего 12 наблюдений.")


def histogram(rows):
    values = [r["waiting"] for r in rows]
    fig, ax = poster(3, "Успею за кофе?",
                     f"В {late_count(rows)} случаях из {len(rows)} следующее извержение наступило раньше 60-й минуты.",
                     "Интервал до следующего извержения, мин", "Число наблюдений")
    counts, edges, patches = ax.hist(values, bins=range(40, 106, 5), rwidth=.9)
    for count, edge, patch in zip(counts, edges, patches):
        patch.set_color(HOT if edge < 60 else WATER)
        if count:
            ax.text(edge+2.5, count+1.3, str(int(count)), ha="center", color=INK, size=11)
    ax.set(xlim=(40, 100), ylim=(0, max(counts)*1.24), xticks=range(40, 101, 5))
    ax.axvline(60, color=GOLD, ls="--", lw=1.5)
    ax.text(61, max(counts)*1.12, "60 минут", color=GOLD, weight="bold", size=12)
    save(fig, "03_coffee.png", "Ширина столбца 5 минут. Левая граница входит в интервал. Ровно 60 минут считаем возвращением вовремя.")


def scatter(rows):
    fig, ax = poster(4, "Два облака и редкие исключения",
                     "Каждая точка показывает одно извержение. Чем правее точка, тем дольше оно длилось.",
                     "Длительность извержения, мин", "Интервал до следующего, мин")
    ax.set(xlim=(1.35, 5.32), ylim=(38, 105))
    ax.xaxis.set_major_locator(MultipleLocator(.5))
    ax.axhline(60, color=GOLD, ls="--", alpha=.8)
    ax.text(5.24, 56, "60 мин", ha="right", color=GOLD, size=11)
    groups = group_by(rows, "kind")
    for start, end, color, kind in zip([1.35, 2.5, 3.5], [2.5, 3.5, 5.32], COLORS, KINDS):
        g = groups[kind]
        ax.axvspan(start, end, color=color, alpha=.045)
        ax.scatter([r["duration"] for r in g], [r["waiting"] for r in g],
                   color=color, s=49, alpha=.78, linewidth=.55, edgecolors=BG)
        ax.text((start+end)/2, 100, kind.upper(), color=color, ha="center", weight="bold", size=10)
    save(fig, "04_clouds.png", "Пунктир отмечает часовой порог. Совпадающие точки могут перекрываться. Связь между величинами не доказывает причину.")


def save_graphs(rows):
    timeline(rows)
    bars(rows)
    histogram(rows)
    scatter(rows)
