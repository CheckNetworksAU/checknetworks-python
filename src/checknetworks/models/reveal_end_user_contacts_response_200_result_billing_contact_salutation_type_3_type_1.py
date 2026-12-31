from typing import Literal

RevealEndUserContactsResponse200ResultBillingContactSalutationType3Type1 = Literal['Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx']

REVEAL_END_USER_CONTACTS_RESPONSE_200_RESULT_BILLING_CONTACT_SALUTATION_TYPE_3_TYPE_1_VALUES: set[RevealEndUserContactsResponse200ResultBillingContactSalutationType3Type1] = { 'Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx',  }

def check_reveal_end_user_contacts_response_200_result_billing_contact_salutation_type_3_type_1(value: str) -> RevealEndUserContactsResponse200ResultBillingContactSalutationType3Type1:
    if value in REVEAL_END_USER_CONTACTS_RESPONSE_200_RESULT_BILLING_CONTACT_SALUTATION_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REVEAL_END_USER_CONTACTS_RESPONSE_200_RESULT_BILLING_CONTACT_SALUTATION_TYPE_3_TYPE_1_VALUES!r}")
