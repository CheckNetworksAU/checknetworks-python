from typing import Literal

TicketCategory = Literal['billing', 'feedback', 'general', 'life_threatening', 'provisioning', 'remote_hands', 'scam_report', 'scam_traceback', 'security_incident', 'site_visit', 'technical']

TICKET_CATEGORY_VALUES: set[TicketCategory] = { 'billing', 'feedback', 'general', 'life_threatening', 'provisioning', 'remote_hands', 'scam_report', 'scam_traceback', 'security_incident', 'site_visit', 'technical',  }

def check_ticket_category(value: str) -> TicketCategory:
    if value in TICKET_CATEGORY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_CATEGORY_VALUES!r}")
