from typing import Literal

PatchAccountBillingDetailsBodyBillingAddressStateType3Type1 = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

PATCH_ACCOUNT_BILLING_DETAILS_BODY_BILLING_ADDRESS_STATE_TYPE_3_TYPE_1_VALUES: set[PatchAccountBillingDetailsBodyBillingAddressStateType3Type1] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_patch_account_billing_details_body_billing_address_state_type_3_type_1(value: str) -> PatchAccountBillingDetailsBodyBillingAddressStateType3Type1:
    if value in PATCH_ACCOUNT_BILLING_DETAILS_BODY_BILLING_ADDRESS_STATE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_ACCOUNT_BILLING_DETAILS_BODY_BILLING_ADDRESS_STATE_TYPE_3_TYPE_1_VALUES!r}")
