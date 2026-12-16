"""VC-01. Допиши номер кадра, размер сеанса и время в секундах."""


def caption(frame: dict, total: int) -> str:
    return f"Сеанс {frame['session_id']}"
