# Итоговый проект: Города России в цифрах

**Автор:** Fedorov Aleksandr, ММ-1

## Исследовательский вопрос

Где сосредоточено население городов из справочника и связаны ли возраст и размер города?

## Данные

Открытый справочник [HFLabs/city](https://github.com/hflabs/city), 1117 записей. Население и год основания взяты составителями из Википедии, остальные сведения — из DaData. Лицензия данных: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

В data/source.csv хранится оригинал, в data/cities.csv — сокращённая таблица для DataLens. У 14 записей пустое поле city; название восстановлено из адреса. Все записи сохранены. Данные не являются переписью 2026 года; географические категории соответствуют исходнику, включая Крым и Севастополь.

## Запуск (Windows)

Открой CMD в папке project:

```cmd
py -m pip install -r requirements.txt
py src/main.py
```

Данные уже в репозитории. download_data.py нужен только для обновления исходного файла (результаты могут измениться). main.py не требует сети.

## Файлы

- src/load_data.py — чтение CSV, восстановление названий, экспорт для DataLens.
- src/analysis.py — сумма, группировки, сортировка, возраст.
- src/numpy_part.py — массив, среднее, максимум, маска, форма, срез, корреляция.
- src/graphs.py — четыре Matplotlib-графика в PNG.
- src/main.py — запуск анализа и сохранение ответов.
- results/answers.txt — численные результаты.
- report.md — пять выводов и ограничения.
- charts/ — SVG-превью на данных и PNG после запуска Python.
- dashboard/INSTRUCTIONS.md — инструкция для DataLens.

## DataLens

Загрузи data/cities.csv. Четыре чарта, два селектора и два вычисляемых поля описаны в dashboard/INSTRUCTIONS.md. В dashboard/LINK.txt нужно вставить публичную ссылку, в dashboard/dashboard.png — скриншот после создания.

## Графики

![Крупнейшие города](charts/01_top_cities.svg)
![История основания](charts/02_foundation.svg)
![Округа](charts/03_districts.svg)
![Возраст и население](charts/04_age_population.svg)
