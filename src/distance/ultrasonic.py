# src/distance/ultrasonic.py
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, List


@dataclass
class UltrasonicSensor:
    """
    Ultrasonic sensor abstraction.
    Currently supports DEMO_MODE without real hardware.
    Real GPIO implementation will be added later.
    """
    demo_mode: bool = True
    demo_values_cm: Optional[List[float]] = None
    _index: int = 0

    def read_distance_cm(self) -> Optional[float]:
        if self.demo_mode:
            if not self.demo_values_cm:
                return None
            distance = float(self.demo_values_cm[self._index % len(self.demo_values_cm)])
            self._index += 1
            return distance

        # TODO: Implement real ultrasonic sensor reading via GPIO
        return None
