from typing import Literal

EndUserDepositAmountCorrectionsItemCorrectedVia = Literal['api', 'portal']

END_USER_DEPOSIT_AMOUNT_CORRECTIONS_ITEM_CORRECTED_VIA_VALUES: set[EndUserDepositAmountCorrectionsItemCorrectedVia] = { 'api', 'portal',  }

def check_end_user_deposit_amount_corrections_item_corrected_via(value: str) -> EndUserDepositAmountCorrectionsItemCorrectedVia:
    if value in END_USER_DEPOSIT_AMOUNT_CORRECTIONS_ITEM_CORRECTED_VIA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DEPOSIT_AMOUNT_CORRECTIONS_ITEM_CORRECTED_VIA_VALUES!r}")
