from typing import Literal

EndUserRepresentativeAuthorityFormType2Type1 = Literal['letter_of_authority', 'other', 'power_of_attorney']

END_USER_REPRESENTATIVE_AUTHORITY_FORM_TYPE_2_TYPE_1_VALUES: set[EndUserRepresentativeAuthorityFormType2Type1] = { 'letter_of_authority', 'other', 'power_of_attorney',  }

def check_end_user_representative_authority_form_type_2_type_1(value: str) -> EndUserRepresentativeAuthorityFormType2Type1:
    if value in END_USER_REPRESENTATIVE_AUTHORITY_FORM_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_REPRESENTATIVE_AUTHORITY_FORM_TYPE_2_TYPE_1_VALUES!r}")
