from typing import Literal

CreateEndUserDepositEventBodyType = Literal['notice', 'repaid', 'termsMet', 'use']

CREATE_END_USER_DEPOSIT_EVENT_BODY_TYPE_VALUES: set[CreateEndUserDepositEventBodyType] = { 'notice', 'repaid', 'termsMet', 'use',  }

def check_create_end_user_deposit_event_body_type(value: str) -> CreateEndUserDepositEventBodyType:
    if value in CREATE_END_USER_DEPOSIT_EVENT_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_DEPOSIT_EVENT_BODY_TYPE_VALUES!r}")
