from typing import Literal

CreateUnwelcomeCaseLetterBodyDelivery = Literal['email', 'own']

CREATE_UNWELCOME_CASE_LETTER_BODY_DELIVERY_VALUES: set[CreateUnwelcomeCaseLetterBodyDelivery] = { 'email', 'own',  }

def check_create_unwelcome_case_letter_body_delivery(value: str) -> CreateUnwelcomeCaseLetterBodyDelivery:
    if value in CREATE_UNWELCOME_CASE_LETTER_BODY_DELIVERY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_UNWELCOME_CASE_LETTER_BODY_DELIVERY_VALUES!r}")
