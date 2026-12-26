"""Clock-injectable scheduler for the three daily auto-briefings (B3).

The host application owns the timer loop: call :meth:`BriefingScheduler.check`
from the main thread (for example once per second). This module creates no
threads, sleeps and real timers, which keeps it deterministic under tests.
"""

from __future__ import annotations

import threading
from datetime import date, datetime
from typing import Callable, ClassVar, Dict, Optional, Protocol, Tuple, Union

from .briefing_engine import (
    BriefingContent,
    BriefingEngine,
    BriefingType,
    SCHEDULED_BRIEFINGS,
)


class Speaker(Protocol):
    """Structural type for objects exposing ``speak(text)`` (e.g. VoiceService)."""

    def speak(self, text: str) -> None:
        """Vocalise a script.

        Args:
            text: Script to speak.

        Returns:
            None.

        Raises:
            Exception: Implementation-specific playback errors.
        """
        ...


class BriefingScheduler:
    """Fire each scheduled briefing at most once per local calendar day."""

    # Single source of truth comes from briefing_engine (docs reference it too).
    SCHEDULE: ClassVar[Dict[Tuple[int, int], BriefingType]] = SCHEDULED_BRIEFINGS

    def __init__(
        self,
        engine: BriefingEngine,
        speak: Union[Callable[[str], None], Speaker],
        clock: Optional[Callable[[], datetime]] = None,
        window_seconds: int = 60,
    ) -> None:
        """Build a scheduler.

        Args:
            engine: BriefingEngine used to generate each BriefingContent.
            speak: Either a ``speak(script)`` callback or an object with a
                ``speak`` method (a VoiceService instance can be passed
                directly). The spoken script is always a single ``str``.
            clock: Zero-argument callable returning the current datetime.
                Defaults to ``datetime.now``; inject a fake clock in tests.
            window_seconds: Seconds after a slot during which a late check
                still fires. Defaults to 60. Must be >= 0.

        Returns:
            None.

        Raises:
            TypeError: If ``speak`` is neither callable nor exposes a callable
                ``speak`` attribute.
            ValueError: If ``window_seconds`` is negative.
        """
        if callable(speak):
            self._speak: Callable[[str], None] = speak
        elif callable(getattr(speak, "speak", None)):
            self._speak = speak.speak  # type: ignore[assignment]
        else:
            raise TypeError(
                "speak must be a callable or an object with a callable speak() method"
            )
        if window_seconds < 0:
            raise ValueError("window_seconds must be >= 0")

        self._engine = engine
        self._clock = clock if clock is not None else datetime.now
        self._window_seconds = window_seconds
        self._lock = threading.Lock()
        # Key: (local calendar date, (hour, minute)) -> generated content.
        self.fired_today: Dict[Tuple[date, Tuple[int, int]], BriefingContent] = {}
        # F-P3-2: bound retries per slot. The GUI calls check() every second;
        # without a cap a deterministic TTS failure would re-spawn speech ~60
        # times inside the window. Two attempts preserve the original intent
        # (one transient retry) without a retry storm.
        self.max_attempts = 2
        self._attempts: Dict[Tuple[date, Tuple[int, int]], int] = {}

    def check(self, now: Optional[datetime] = None) -> int:
        """Fire any scheduled slot that is due and has not fired today.

        A slot is due when ``now`` is at or after the slot time and within
        ``window_seconds`` of it (inclusive). All slots are evaluated against
        the same ``now`` so a single tick cannot fire the same slot twice.

        Args:
            now: Optional explicit datetime. When omitted, the injected
                ``clock`` is called to obtain the current time.

        Returns:
            Number of briefings fired by this call (0, 1, or 3 with the
            built-in schedule).

        Raises:
            Exception: Errors from ``generate_brief`` or the speak callback are
                propagated; the slot is left unmarked so a later tick inside
                the window may retry.
        """
        current = now if now is not None else self._clock()
        with self._lock:
            fired = 0
            for slot, brief_type in self.SCHEDULE.items():
                key = (current.date(), slot)
                if key in self.fired_today:
                    continue
                slot_time = current.replace(
                    hour=slot[0], minute=slot[1], second=0, microsecond=0
                )
                elapsed = (current - slot_time).total_seconds()
                if not 0.0 <= elapsed <= self._window_seconds:
                    continue

                # F-P3-2: cap attempts so a permanently broken TTS cannot be
                # re-spawned on every 1s GUI tick. The slot is marked as fired
                # (with no content) once the cap is reached, so it stays
                # once-per-day even on failure.
                if self._attempts.get(key, 0) >= self.max_attempts:
                    continue
                self._attempts[key] = self._attempts.get(key, 0) + 1
                brief = self._engine.generate_brief(brief_type)
                try:
                    self._speak(brief.spoken_script)
                except Exception:
                    if self._attempts[key] >= self.max_attempts:
                        # Give up for the day; no retry storm.
                        self.fired_today[key] = brief
                    raise
                # Mark after a successful speak so a transient TTS failure can
                # be retried on the next tick while still inside the window.
                self.fired_today[key] = brief
                fired += 1
            return fired

    def reset(self) -> None:
        """Clear all per-day fire markers (intended for tests/re-initialisation).

        Args:
            None.

        Returns:
            None.

        Raises:
            None.
        """
        with self._lock:
            self.fired_today.clear()
            self._attempts.clear()
