from typing import Literal

PatchTicketBodyPriority = Literal['high', 'low', 'normal', 'urgent']

PATCH_TICKET_BODY_PRIORITY_VALUES: set[PatchTicketBodyPriority] = { 'high', 'low', 'normal', 'urgent',  }

def check_patch_ticket_body_priority(value: str) -> PatchTicketBodyPriority:
    if value in PATCH_TICKET_BODY_PRIORITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_TICKET_BODY_PRIORITY_VALUES!r}")
