from typing import Literal

UnwelcomeCaseEntryDeliveryType3Type1 = Literal['email', 'own']

UNWELCOME_CASE_ENTRY_DELIVERY_TYPE_3_TYPE_1_VALUES: set[UnwelcomeCaseEntryDeliveryType3Type1] = { 'email', 'own',  }

def check_unwelcome_case_entry_delivery_type_3_type_1(value: str) -> UnwelcomeCaseEntryDeliveryType3Type1:
    if value in UNWELCOME_CASE_ENTRY_DELIVERY_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UNWELCOME_CASE_ENTRY_DELIVERY_TYPE_3_TYPE_1_VALUES!r}")
