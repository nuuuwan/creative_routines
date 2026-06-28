from dataclasses import dataclass


@dataclass
class RoutineItem:
    start: float  # hour in [0, 24)
    end: float  # hour in (0, 24]  (end > start)
    type: (
        str  # 'sleep' | 'deepwork' | 'leisure' | 'work' | 'exercise' | 'food'
    )
    details: str  # short label shown on the chart
