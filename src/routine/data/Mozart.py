"""Mozart's daily routine – Vienna, c. 1781.

Sources: Mason Currey, *Daily Rituals: How Artists Work* (2013).
Quote: "I often go on writing until one – and am up again at six."
"""

from ..Routine import Routine
from ..RoutineItem import RoutineItem


class Mozart(Routine):
    def __init__(self):
        super().__init__(
            name='Wolfgang Amadeus Mozart',
            subtitle='Vienna, c. 1781',
            items=[
                # "am up again at six" → compose late into the night
                RoutineItem(
                    start=0, end=1, type='deepwork', details='Compose'
                ),
                RoutineItem(start=1, end=6, type='sleep', details='Sleep'),
                RoutineItem(
                    start=6, end=7, type='leisure', details='Dressing'
                ),
                RoutineItem(
                    start=7, end=9, type='deepwork', details='Compose'
                ),
                RoutineItem(start=9, end=13, type='work', details='Lessons'),
                RoutineItem(
                    start=13,
                    end=15,
                    type='leisure',
                    details='Lunch and social',
                ),
                RoutineItem(
                    start=15,
                    end=20,
                    type='deepwork',
                    details='Compose or concerts',
                ),
                RoutineItem(
                    start=20,
                    end=23,
                    type='leisure',
                    details='Courting Constanze',
                ),
                RoutineItem(
                    start=23, end=24, type='deepwork', details='Compose'
                ),
            ],
        )
