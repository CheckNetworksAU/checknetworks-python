from typing import Literal

QuoteSlr = Literal['Isolated', 'Major Rural', 'Metropolitan', 'Minor Rural', 'Regional Centre', 'Remote', 'Urban']

QUOTE_SLR_VALUES: set[QuoteSlr] = { 'Isolated', 'Major Rural', 'Metropolitan', 'Minor Rural', 'Regional Centre', 'Remote', 'Urban',  }

def check_quote_slr(value: str) -> QuoteSlr:
    if value in QUOTE_SLR_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUOTE_SLR_VALUES!r}")
