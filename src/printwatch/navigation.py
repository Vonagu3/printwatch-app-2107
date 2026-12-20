"""VC-02. Добавь шаг вперёд и назад. Не выходи за границы списка."""


def move(index: int, step: int, total: int) -> int:
    """Вернуть индекс после шага step, не выходя за границы списка кадров."""
    if total <= 0:
        return 0
    target = index + step
    if target < 0:
        return 0
    if target >= total:
        return total - 1
    return target
