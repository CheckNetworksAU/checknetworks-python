from typing import Literal

TicketComplaintType0ConsentMethodType3Type1 = Literal['email', 'in_person', 'phone', 'portal', 'post', 'sms']

TICKET_COMPLAINT_TYPE_0_CONSENT_METHOD_TYPE_3_TYPE_1_VALUES: set[TicketComplaintType0ConsentMethodType3Type1] = { 'email', 'in_person', 'phone', 'portal', 'post', 'sms',  }

def check_ticket_complaint_type_0_consent_method_type_3_type_1(value: str) -> TicketComplaintType0ConsentMethodType3Type1:
    if value in TICKET_COMPLAINT_TYPE_0_CONSENT_METHOD_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_COMPLAINT_TYPE_0_CONSENT_METHOD_TYPE_3_TYPE_1_VALUES!r}")
