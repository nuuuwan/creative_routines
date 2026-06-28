from dataclasses import dataclass, field
from typing import List, Optional

from .RoutineItem import RoutineItem


@dataclass
class Routine:
    name: str
    subtitle: str = ''
    items: List[RoutineItem] = field(default_factory=list)
    image_path: Optional[str] = None  # optional portrait / centre image
