from typing import Literal

HardshipNoticeKind = Literal['confirmed', 'credit_action', 'declined', 'evidence_requested', 'offer', 'offer_reminder', 'received', 'review_outcome']

HARDSHIP_NOTICE_KIND_VALUES: set[HardshipNoticeKind] = { 'confirmed', 'credit_action', 'declined', 'evidence_requested', 'offer', 'offer_reminder', 'received', 'review_outcome',  }

def check_hardship_notice_kind(value: str) -> HardshipNoticeKind:
    if value in HARDSHIP_NOTICE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_NOTICE_KIND_VALUES!r}")
