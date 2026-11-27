from typing import Literal

NoticeStatus = Literal['bounced', 'delivered', 'failed', 'queued', 'sent', 'suppressed']

NOTICE_STATUS_VALUES: set[NoticeStatus] = { 'bounced', 'delivered', 'failed', 'queued', 'sent', 'suppressed',  }

def check_notice_status(value: str) -> NoticeStatus:
    if value in NOTICE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NOTICE_STATUS_VALUES!r}")
