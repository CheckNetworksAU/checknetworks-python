from typing import Literal

ChargeQuoteRespondedViaType3Type1 = Literal['api', 'portal', 'request_form']

CHARGE_QUOTE_RESPONDED_VIA_TYPE_3_TYPE_1_VALUES: set[ChargeQuoteRespondedViaType3Type1] = { 'api', 'portal', 'request_form',  }

def check_charge_quote_responded_via_type_3_type_1(value: str) -> ChargeQuoteRespondedViaType3Type1:
    if value in CHARGE_QUOTE_RESPONDED_VIA_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHARGE_QUOTE_RESPONDED_VIA_TYPE_3_TYPE_1_VALUES!r}")
