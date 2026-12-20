"""バネ本数の計算（T-001）。"""


def _check_segments(segments: int) -> None:
    if segments < 1:
        raise ValueError(f"segments は1以上が必要です: {segments}")


def springs_a(vertebrae: int, segments: int) -> int:
    """A案：(椎骨枚数 - 1) × 3 × セグメント数。"""
    if vertebrae < 2:
        raise ValueError(f"vertebrae は2以上が必要です: {vertebrae}")
    _check_segments(segments)
    return (vertebrae - 1) * 3 * segments


def springs_b(segments: int) -> int:
    """B案：1本 × セグメント数。"""
    _check_segments(segments)
    return 1 * segments
