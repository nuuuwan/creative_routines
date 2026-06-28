"""Pipeline – regenerate all routine visualisations."""

import os

from src.routine import Routine, RoutineItem, RoutineVis

MY = Routine(
    name='Wolfgang Amadeus Mozart',
    subtitle='Vienna, c. 1781',
    items=[
        # "am up again at six" → compose late into the night
        RoutineItem(start=0, end=6, type='sleep', details='Sleep'),
        RoutineItem(
            start=6,
            end=7,
            type='leisure',
            details='Wake up and drink turmeric, ginger and lime with water',
        ),
        RoutineItem(
            start=7,
            end=9,
            type='exercise',
            details='Got for a walk. Shower and shave.',
        ),
        RoutineItem(start=9, end=12, type='deepwork', details='Writing'),
        RoutineItem(start=12, end=13, type='leisure', details='Light lunch'),
        RoutineItem(
            start=13,
            end=16,
            type='work',
            details='Meetings, Meet people, Read',
        ),
        RoutineItem(
            start=16,
            end=17,
            type='exercise',
            details='Swim or Yoga',
        ),
        RoutineItem(start=17, end=18, type='leisure', details='Dinner'),
        RoutineItem(start=18, end=21, type='work', details='Read'),
        RoutineItem(start=21, end=24, type='sleep', details='Sleep'),
    ],
)


def main() -> None:
    RoutineVis([MY]).render(
        output_path=os.path.join("images", 'my_routine.png'),
        figsize=(10, 10),
    )


if __name__ == '__main__':
    main()
