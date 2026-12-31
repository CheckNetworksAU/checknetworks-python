from typing import Literal

AcceptEndUserHardshipOfferBodyMethod = Literal['email', 'in_person', 'phone', 'post', 'sms']

ACCEPT_END_USER_HARDSHIP_OFFER_BODY_METHOD_VALUES: set[AcceptEndUserHardshipOfferBodyMethod] = { 'email', 'in_person', 'phone', 'post', 'sms',  }

def check_accept_end_user_hardship_offer_body_method(value: str) -> AcceptEndUserHardshipOfferBodyMethod:
    if value in ACCEPT_END_USER_HARDSHIP_OFFER_BODY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ACCEPT_END_USER_HARDSHIP_OFFER_BODY_METHOD_VALUES!r}")
