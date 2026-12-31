from typing import Literal

CreateEndUserRepresentativeBodyAuthorityFormType3Type1 = Literal['letter_of_authority', 'other', 'power_of_attorney']

CREATE_END_USER_REPRESENTATIVE_BODY_AUTHORITY_FORM_TYPE_3_TYPE_1_VALUES: set[CreateEndUserRepresentativeBodyAuthorityFormType3Type1] = { 'letter_of_authority', 'other', 'power_of_attorney',  }

def check_create_end_user_representative_body_authority_form_type_3_type_1(value: str) -> CreateEndUserRepresentativeBodyAuthorityFormType3Type1:
    if value in CREATE_END_USER_REPRESENTATIVE_BODY_AUTHORITY_FORM_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_REPRESENTATIVE_BODY_AUTHORITY_FORM_TYPE_3_TYPE_1_VALUES!r}")
