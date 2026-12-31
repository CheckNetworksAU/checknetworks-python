from typing import Literal

PutTicketComplaintSaleRemedyBodyRemedy = Literal['correction', 'equivalent_service', 'refund', 'termination']

PUT_TICKET_COMPLAINT_SALE_REMEDY_BODY_REMEDY_VALUES: set[PutTicketComplaintSaleRemedyBodyRemedy] = { 'correction', 'equivalent_service', 'refund', 'termination',  }

def check_put_ticket_complaint_sale_remedy_body_remedy(value: str) -> PutTicketComplaintSaleRemedyBodyRemedy:
    if value in PUT_TICKET_COMPLAINT_SALE_REMEDY_BODY_REMEDY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PUT_TICKET_COMPLAINT_SALE_REMEDY_BODY_REMEDY_VALUES!r}")
