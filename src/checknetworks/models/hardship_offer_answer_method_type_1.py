from typing import Literal

HardshipOfferAnswerMethodType1 = Literal['email', 'in_person', 'phone', 'portal', 'post', 'sms']

HARDSHIP_OFFER_ANSWER_METHOD_TYPE_1_VALUES: set[HardshipOfferAnswerMethodType1] = { 'email', 'in_person', 'phone', 'portal', 'post', 'sms',  }

def check_hardship_offer_answer_method_type_1(value: str) -> HardshipOfferAnswerMethodType1:
    if value in HARDSHIP_OFFER_ANSWER_METHOD_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_OFFER_ANSWER_METHOD_TYPE_1_VALUES!r}")
