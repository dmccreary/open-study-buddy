# Two buttons, each counted once per press.

import time
from machine import Pin

import config


class Buttons:
    def __init__(self):
        self.pins = {
            "next": Pin(config.BUTTON_NEXT_PIN, Pin.IN, Pin.PULL_UP),
            "category": Pin(config.BUTTON_CATEGORY_PIN, Pin.IN, Pin.PULL_UP),
        }
        self.down = {name: False for name in self.pins}
        self.changed = {name: 0 for name in self.pins}

    def pressed(self):
        """Return "next" or "category" once per new press, else None."""
        now = time.ticks_ms()
        for name, pin in self.pins.items():
            is_down = pin.value() == 0
            if (is_down != self.down[name] and time.ticks_diff(
                    now, self.changed[name]) >= config.DEBOUNCE_MS):
                self.down[name] = is_down
                self.changed[name] = now
                if is_down:
                    return name
        return None
