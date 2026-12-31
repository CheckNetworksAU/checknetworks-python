from typing import Literal

CreateUnwelcomeCaseLetterBodyLetter = Literal['acknowledgement', 'disconnection', 'firstWarning', 'options', 'secondWarning', 'suspension']

CREATE_UNWELCOME_CASE_LETTER_BODY_LETTER_VALUES: set[CreateUnwelcomeCaseLetterBodyLetter] = { 'acknowledgement', 'disconnection', 'firstWarning', 'options', 'secondWarning', 'suspension',  }

def check_create_unwelcome_case_letter_body_letter(value: str) -> CreateUnwelcomeCaseLetterBodyLetter:
    if value in CREATE_UNWELCOME_CASE_LETTER_BODY_LETTER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_UNWELCOME_CASE_LETTER_BODY_LETTER_VALUES!r}")
