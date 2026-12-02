from typing import Literal

VoicePlanChangePreviewDirection = Literal['downgrade', 'upgrade']

VOICE_PLAN_CHANGE_PREVIEW_DIRECTION_VALUES: set[VoicePlanChangePreviewDirection] = { 'downgrade', 'upgrade',  }

def check_voice_plan_change_preview_direction(value: str) -> VoicePlanChangePreviewDirection:
    if value in VOICE_PLAN_CHANGE_PREVIEW_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_PLAN_CHANGE_PREVIEW_DIRECTION_VALUES!r}")
