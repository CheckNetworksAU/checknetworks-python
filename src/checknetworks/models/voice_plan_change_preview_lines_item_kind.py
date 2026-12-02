from typing import Literal

VoicePlanChangePreviewLinesItemKind = Literal['charge', 'credit']

VOICE_PLAN_CHANGE_PREVIEW_LINES_ITEM_KIND_VALUES: set[VoicePlanChangePreviewLinesItemKind] = { 'charge', 'credit',  }

def check_voice_plan_change_preview_lines_item_kind(value: str) -> VoicePlanChangePreviewLinesItemKind:
    if value in VOICE_PLAN_CHANGE_PREVIEW_LINES_ITEM_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_PLAN_CHANGE_PREVIEW_LINES_ITEM_KIND_VALUES!r}")
