import sqlite3
import tkinter as tk
from pathlib import Path
from tkinter import ttk

from . import annotation, caption, navigation, store

NAVY, TEXT, MUTED, MINT = "#132d36", "#172e39", "#445f68", "#a9ebd3"
PAPER, WHITE, GREEN = "#eff4f1", "#ffffff", "#076451"


def create_window(db_path: Path = store.DEFAULT_DB) -> tk.Tk:
    db = store.connect(db_path)
    root = tk.Tk()
    root.title("Видеоконтроль 3D-печати  ·  2107")
    root.geometry("1000x710")
    root.minsize(790, 610)
    root.configure(bg=PAPER)
    root.bind("<Destroy>", lambda event: db.close() if event.widget is root else None)

    def label(parent, text="", size=12, color=TEXT, bold=False, **kwargs):
        font = ("Arial", size, "bold" if bold else "normal")
        return tk.Label(parent, text=text, bg=parent["bg"], fg=color, font=font, **kwargs)

    head = tk.Frame(root, bg=NAVY, padx=22, pady=14)
    head.pack(fill="x")
    label(head, "Видеоконтроль   /   2107", 18, WHITE, True).pack(side="left")
    label(head, "АРХИВ   •   FULLHEAT   /   0000CB", 11, MINT, True).pack(side="right")
    main = tk.Frame(root, bg=PAPER)
    main.pack(fill="both", expand=True, padx=18, pady=16)
    right = tk.Frame(main, bg=WHITE, padx=16, pady=12)
    right.pack(side="right", fill="y", padx=(14, 0))
    left = tk.Frame(main, bg=NAVY, padx=12, pady=10)
    left.pack(side="left", fill="both", expand=True)
    title = label(left, size=15, color=WHITE, bold=True)
    title.pack()
    details = label(left, color=MINT, size=11)
    details.pack(side="bottom")
    photo = label(left, color=WHITE)
    photo.pack(expand=True, fill="both", pady=6)

    def section(text):
        label(right, text, 11, GREEN, True).pack(anchor="w", pady=(8, 3))

    section("01    /    УЧЕБНЫЙ СЕАНС")
    session = ttk.Combobox(right, values=list(store.SESSIONS), state="readonly", width=25)
    session.pack(fill="x", pady=4)
    session.current(0)
    label(right, "Три фрагмента одной печати", 11, MUTED).pack(anchor="w")
    section("02    /    КАДР")
    picker = ttk.Combobox(right, state="readonly", width=25)
    picker.pack(fill="x", pady=3)
    buttons = tk.Frame(right, bg=WHITE)
    buttons.pack(fill="x")
    for step, text in [(-1, "← Назад"), (1, "Вперёд →")]:
        ttk.Button(buttons, text=text, command=lambda s=step: change(s)).pack(
            side="left", expand=True, fill="x"
        )
    section("03    /    МОЯ ОЦЕНКА")
    for choice in store.LABELS.values():
        ttk.Button(right, text=choice, command=lambda value=choice: mark(value)).pack(
            fill="x", pady=2
        )
    result = label(right, size=12, color=GREEN, bold=True)
    result.pack(anchor="w", pady=(8, 0))
    count = label(right, color=MUTED, size=11)
    count.pack(anchor="w")
    progress = ttk.Progressbar(right, maximum=10)
    progress.pack(fill="x", pady=7)
    notice = label(right, size=11, color=MUTED, wraplength=265, justify="left")
    notice.pack(anchor="w", pady=5)
    ttk.Button(
        right, text="Путь к базе SQLite", command=lambda: notice.configure(text=str(db_path))
    ).pack(side="bottom", fill="x")
    rows = []

    def show(*_):
        if not rows:
            return
        frame = rows[picker.current()]
        title.configure(text=caption.caption(frame, len(rows)))
        details.configure(text=f"{frame['id']}   /   ≈ {frame['seconds']} с от начала видео")
        try:
            img = tk.PhotoImage(file=store.FRAMES / frame["image_ref"])
            photo.configure(image=img, text="")
            photo.image = img
        except tk.TclError:
            photo.configure(image="", text="Файл кадра недоступен")
            photo.image = None
        result.configure(text="Сохранено • " + store.LABELS.get(frame["label"], "пока пусто"))
        n = sum(r["label"] is not None for r in rows)
        count.configure(text=f"Размечено в сеансе   {n} из {len(rows)}")
        progress["value"] = n
        notice.configure(
            text="Учебный сигнал. Проверьте кадр самостоятельно."
            if frame["reason"]
            else "Оценки сохраняются на этом компьютере. Сигналы учебные."
        )

    def change(step):
        old = picker.current()
        new = navigation.move(old, step, len(rows))
        if not 0 <= new < len(rows):
            notice.configure(text="VC-02 · Проверь границы индекса.")
        elif old == new:
            notice.configure(text="VC-02 · Проверь функцию move. Кадры можно выбрать из списка.")
        else:
            picker.current(new)
            show()

    def mark(choice):
        code = annotation.annotation_for(choice)
        if photo.image is None or not rows:
            notice.configure(text="Без изображения нельзя поставить оценку.")
        elif code not in store.LABELS:
            notice.configure(text="VC-03 · Добавь обработку этого выбора в annotation.py.")
        else:
            frame = rows[picker.current()]
            try:
                store.save(db, frame["id"], code)
            except sqlite3.Error:
                notice.configure(text="Запись не удалась. Проверь доступ к базе SQLite.")
                return
            frame["label"] = code
            show()

    def load(*_):
        rows[:] = store.frames(db, session.get())
        picker.configure(values=[f"{r['id']}    /    {r['position']} из {len(rows)}" for r in rows])
        if rows:
            picker.current(0)
            show()

    session.bind("<<ComboboxSelected>>", load)
    picker.bind("<<ComboboxSelected>>", show)
    load()
    return root


def main() -> None:
    create_window().mainloop()
