from typing import Literal

TicketSaleRemedyRemedy = Literal['correction', 'equivalent_service', 'refund', 'termination']

TICKET_SALE_REMEDY_REMEDY_VALUES: set[TicketSaleRemedyRemedy] = { 'correction', 'equivalent_service', 'refund', 'termination',  }

def check_ticket_sale_remedy_remedy(value: str) -> TicketSaleRemedyRemedy:
    if value in TICKET_SALE_REMEDY_REMEDY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_SALE_REMEDY_REMEDY_VALUES!r}")
