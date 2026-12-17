from load_data import ROOT, load_data
from analysis import KINDS, check_forecast, group_by, late_count, mean_margin, mean_wait
from graphs import save_graphs
from numpy_part import numpy_summary


def answers(rows):
    groups = group_by(rows, "kind")
    leader = max(groups, key=lambda k: mean_wait(groups[k]))
    gap = mean_wait(groups["Длинное"]) - mean_wait(groups["Короткое"])
    base, improved = check_forecast(rows)
    lines = [
        f"Извержений — {len(rows)}",
        f"Средний интервал — {mean_wait(rows):.2f} мин",
        f"Лидер по среднему интервалу — {leader}",
        f"Разница между длинными и короткими — {gap:.2f} мин",
        f"Средний запас при возвращении на 60-й минуте — {mean_margin(rows):+.2f} мин",
        f"Опоздания — {late_count(rows)} из {len(rows)} ({late_count(rows)/len(rows):.1%})",
        "", "Средние интервалы и опоздания по группам"
    ]
    for kind in KINDS:
        group = groups[kind]
        lines.append(f"{kind} — {mean_wait(group):.2f} мин, опозданий {late_count(group)}/{len(group)}")
    lines.append("\nСредний интервал по блокам из 16 записей")
    for number, group in group_by(rows, "block").items():
        lines.append(f"Блок {number:02} — {mean_wait(group):.2f} мин")
    lines.extend(["", f"Средняя абсолютная ошибка на последних {len(rows)-180} записях",
                  f"Единое среднее — {base:.2f} мин", f"По группам — {improved:.2f} мин",
                  f"Снижение ошибки — {1-improved/base:.1%}", "", "NumPy"])
    return "\n".join(lines + numpy_summary(rows))


def main():
    rows = load_data()
    text = answers(rows)
    print(text)
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/answers.txt").write_text(text + "\n", encoding="utf-8")
    save_graphs(rows)


if __name__ == "__main__":
    main()
