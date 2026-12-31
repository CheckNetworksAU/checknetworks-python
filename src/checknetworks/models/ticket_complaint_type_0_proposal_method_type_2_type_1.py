from typing import Literal

TicketComplaintType0ProposalMethodType2Type1 = Literal['email', 'in_person', 'phone', 'portal', 'post', 'sms']

TICKET_COMPLAINT_TYPE_0_PROPOSAL_METHOD_TYPE_2_TYPE_1_VALUES: set[TicketComplaintType0ProposalMethodType2Type1] = { 'email', 'in_person', 'phone', 'portal', 'post', 'sms',  }

def check_ticket_complaint_type_0_proposal_method_type_2_type_1(value: str) -> TicketComplaintType0ProposalMethodType2Type1:
    if value in TICKET_COMPLAINT_TYPE_0_PROPOSAL_METHOD_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_COMPLAINT_TYPE_0_PROPOSAL_METHOD_TYPE_2_TYPE_1_VALUES!r}")
