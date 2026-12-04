from typing import Literal

ResidentialLineSettingsCurrency = Literal['AUD']

RESIDENTIAL_LINE_SETTINGS_CURRENCY_VALUES: set[ResidentialLineSettingsCurrency] = { 'AUD',  }

def check_residential_line_settings_currency(value: str) -> ResidentialLineSettingsCurrency:
    if value in RESIDENTIAL_LINE_SETTINGS_CURRENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESIDENTIAL_LINE_SETTINGS_CURRENCY_VALUES!r}")
