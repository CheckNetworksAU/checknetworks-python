from typing import Literal

DeclineEndUserHardshipOfferBodyMethod = Literal['email', 'in_person', 'phone', 'post', 'sms']

DECLINE_END_USER_HARDSHIP_OFFER_BODY_METHOD_VALUES: set[DeclineEndUserHardshipOfferBodyMethod] = { 'email', 'in_person', 'phone', 'post', 'sms',  }

def check_decline_end_user_hardship_offer_body_method(value: str) -> DeclineEndUserHardshipOfferBodyMethod:
    if value in DECLINE_END_USER_HARDSHIP_OFFER_BODY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DECLINE_END_USER_HARDSHIP_OFFER_BODY_METHOD_VALUES!r}")
