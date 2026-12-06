# Видеоконтроль 3D-печати

Учебное приложение команды из трёх учеников 7 класса. Руководитель и владелец репозитория — [Николай Иртуганов](https://github.com/Vonagu3).

[Портал проекта](https://www.irtuganov.pro/printwatch-2107/) · [Первое занятие](https://www.irtuganov.pro/printwatch-2107/#lessons) · [Задачи](https://github.com/Vonagu3/printwatch-app-2107/issues) · [Правила работы](CONTRIBUTING.md)

## Состояние первого коммита

Приложение открывает пустое окно Tkinter. В репозитории только пакет Python, запуск, проверки и правила команды. Камеры, модели, обработка кадров, журнал и API будут реализованы последующими задачами.

Готовый код эталонного приложения не перенесён. Для первого урока не нужны USB-камера, ML-библиотеки и доступ к Supabase.

## Подготовка

Нужны Git, Python 3.12 и Tkinter. Проверьте Tk до урока: команда `python -m tkinter` должна открыть небольшое системное окно. Если Tkinter отсутствует, установите поддержку Tk для выбранного Python вместе с руководителем. На Linux она обычно поставляется отдельным системным пакетом.

```sh
git clone https://github.com/Vonagu3/printwatch-app-2107.git
cd printwatch-app-2107
```

На macOS/Linux:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install --editable ".[dev]"
.venv/bin/python -m printwatch
```

На Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --editable ".[dev]"
.\.venv\Scripts\python.exe -m printwatch
```

Активация окружения не обязательна: команды явно используют его Python. Ожидаемый результат — пустое окно «Видеоконтроль 3D-печати» размером 900 × 600. Закрытие окна завершает приложение.

## Где писать код

- `src/printwatch/app.py` — создание окна и запуск.
- `src/printwatch/__main__.py` — запуск через `python -m printwatch`.
- `src/printwatch/` — папка первых ученических компонентов.

В первом уроке три участника создают `header.py`, `preview_placeholder.py` и `source_notice.py`. Эти файлы пока отсутствуют. Функции возвращают виджет, а руководитель соединит их вызовы в окне отдельным PR после review.

## Проверка

Команды выполняются Python из `.venv`; на Windows используйте `.\.venv\Scripts\python.exe`:

```sh
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check .
.venv/bin/python -m compileall -q src
.venv/bin/python -m pip check
.venv/bin/python -m pip wheel --no-deps . --wheel-dir dist
```

Для автоматического форматирования: `.venv/bin/python -m ruff format .`. GitHub Actions проверяет пакет и открытие окна на Linux, Windows и macOS. Тесты правил обработки добавляем вместе с самими правилами.

В первом PR покажите своё изменение окна и опишите ручную проверку. Порядок веток, review и приёмки — в [CONTRIBUTING.md](CONTRIBUTING.md).
