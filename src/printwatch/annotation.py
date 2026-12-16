"""VC-03. Добавь «Норма» и «Проблема». Незнакомый выбор не сохраняем."""


def annotation_for(choice: str) -> str | None:
    if choice == "Не видно":
        return "unclear"
    return None
