from typing import Literal

UnwelcomeCaseEntryLetterType2Type1 = Literal['acknowledgement', 'disconnection', 'firstWarning', 'options', 'secondWarning', 'suspension']

UNWELCOME_CASE_ENTRY_LETTER_TYPE_2_TYPE_1_VALUES: set[UnwelcomeCaseEntryLetterType2Type1] = { 'acknowledgement', 'disconnection', 'firstWarning', 'options', 'secondWarning', 'suspension',  }

def check_unwelcome_case_entry_letter_type_2_type_1(value: str) -> UnwelcomeCaseEntryLetterType2Type1:
    if value in UNWELCOME_CASE_ENTRY_LETTER_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UNWELCOME_CASE_ENTRY_LETTER_TYPE_2_TYPE_1_VALUES!r}")
