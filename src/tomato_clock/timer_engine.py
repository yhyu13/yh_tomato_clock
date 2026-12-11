from enum import Enum
from typing import Callable, List, Dict, Any

class TimerState(str, Enum):
    IDLE = "IDLE"
    FOCUS = "FOCUS"
    SHORT_BREAK = "SHORT_BREAK"
    LONG_BREAK = "LONG_BREAK"
    PAUSED = "PAUSED"

class TimerEvent(str, Enum):
    ON_TICK = "ON_TICK"
    ON_STATE_CHANGE = "ON_STATE_CHANGE"
    ON_INTERVAL_CHECK = "ON_INTERVAL_CHECK"
    ON_SESSION_COMPLETE = "ON_SESSION_COMPLETE"

class TimerEngine:
    def __init__(
        self,
        focus_minutes: int = 25,
        short_break_minutes: int = 5,
        long_break_minutes: int = 15,
        interval_check_minutes: int = 10,
        long_break_interval: int = 4
    ):
        self.focus_minutes = focus_minutes
        self.short_break_minutes = short_break_minutes
        self.long_break_minutes = long_break_minutes
        self.interval_check_minutes = interval_check_minutes
        self.long_break_interval = long_break_interval

        self.state = TimerState.IDLE
        self.previous_state = TimerState.IDLE
        self.remaining_seconds = self.focus_minutes * 60
        self.elapsed_focus_seconds = 0
        self.completed_pomodoros = 0
        self.last_checked_interval_block = 0
        self._listeners: List[Callable[[TimerEvent, Dict[str, Any]], None]] = []

    def subscribe(self, callback: Callable[[TimerEvent, Dict[str, Any]], None]):
        self._listeners.append(callback)

    def _emit(self, event: TimerEvent, payload: Dict[str, Any] = None):
        if payload is None:
            payload = {}
        for callback in self._listeners:
            callback(event, payload)

    def start(self):
        if self.state in (TimerState.IDLE, TimerState.PAUSED):
            new_state = self.previous_state if self.state == TimerState.PAUSED else TimerState.FOCUS
            self.state = new_state
            self._emit(TimerEvent.ON_STATE_CHANGE, {"state": self.state})

    def pause(self):
        if self.state in (TimerState.FOCUS, TimerState.SHORT_BREAK, TimerState.LONG_BREAK):
            self.previous_state = self.state
            self.state = TimerState.PAUSED
            self._emit(TimerEvent.ON_STATE_CHANGE, {"state": self.state})

    def reset(self):
        self.state = TimerState.IDLE
        self.remaining_seconds = self.focus_minutes * 60
        self.elapsed_focus_seconds = 0
        self.last_checked_interval_block = 0
        self._emit(TimerEvent.ON_STATE_CHANGE, {"state": self.state})

    def tick(self, delta_seconds: int = 1):
        if self.state not in (TimerState.FOCUS, TimerState.SHORT_BREAK, TimerState.LONG_BREAK):
            return

        self.remaining_seconds = max(0, self.remaining_seconds - delta_seconds)

        if self.state == TimerState.FOCUS:
            self.elapsed_focus_seconds += delta_seconds
            
            # 检查 10 分钟锚点节拍
            if self.interval_check_minutes > 0:
                current_block = self.elapsed_focus_seconds // (self.interval_check_minutes * 60)
                if current_block > self.last_checked_interval_block:
                    self.last_checked_interval_block = current_block
                    self._emit(TimerEvent.ON_INTERVAL_CHECK, {
                        "elapsed_minutes": current_block * self.interval_check_minutes,
                        "session_elapsed_seconds": self.elapsed_focus_seconds
                    })

        self._emit(TimerEvent.ON_TICK, {
            "remaining_seconds": self.remaining_seconds,
            "state": self.state
        })

        if self.remaining_seconds == 0:
            self._complete_session()

    def _complete_session(self):
        old_state = self.state
        if old_state == TimerState.FOCUS:
            self.completed_pomodoros += 1
            self._emit(TimerEvent.ON_SESSION_COMPLETE, {
                "completed_pomodoros": self.completed_pomodoros,
                "session_type": "FOCUS"
            })
            if self.completed_pomodoros % self.long_break_interval == 0:
                self.state = TimerState.LONG_BREAK
                self.remaining_seconds = self.long_break_minutes * 60
            else:
                self.state = TimerState.SHORT_BREAK
                self.remaining_seconds = self.short_break_minutes * 60
        else:
            self.state = TimerState.IDLE
            self.remaining_seconds = self.focus_minutes * 60
            self.elapsed_focus_seconds = 0
            self.last_checked_interval_block = 0
            self._emit(TimerEvent.ON_SESSION_COMPLETE, {"session_type": old_state})

        self._emit(TimerEvent.ON_STATE_CHANGE, {"state": self.state})
