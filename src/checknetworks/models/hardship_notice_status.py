from typing import Literal

HardshipNoticeStatus = Literal['failed', 'not_sent', 'sent']

HARDSHIP_NOTICE_STATUS_VALUES: set[HardshipNoticeStatus] = { 'failed', 'not_sent', 'sent',  }

def check_hardship_notice_status(value: str) -> HardshipNoticeStatus:
    if value in HARDSHIP_NOTICE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_NOTICE_STATUS_VALUES!r}")
