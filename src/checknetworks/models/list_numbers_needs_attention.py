from typing import Literal

ListNumbersNeedsAttention = Literal['numberMissingFromIpnd', 'numberReleaseDeclined']

LIST_NUMBERS_NEEDS_ATTENTION_VALUES: set[ListNumbersNeedsAttention] = { 'numberMissingFromIpnd', 'numberReleaseDeclined',  }

def check_list_numbers_needs_attention(value: str) -> ListNumbersNeedsAttention:
    if value in LIST_NUMBERS_NEEDS_ATTENTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NUMBERS_NEEDS_ATTENTION_VALUES!r}")
