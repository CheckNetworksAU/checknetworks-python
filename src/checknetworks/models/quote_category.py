from typing import Literal

QuoteCategory = Literal['Connect']

QUOTE_CATEGORY_VALUES: set[QuoteCategory] = { 'Connect',  }

def check_quote_category(value: str) -> QuoteCategory:
    if value in QUOTE_CATEGORY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUOTE_CATEGORY_VALUES!r}")
