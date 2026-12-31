from typing import Literal

EndUserAgreementRecordedVia = Literal['api', 'end_user', 'portal']

END_USER_AGREEMENT_RECORDED_VIA_VALUES: set[EndUserAgreementRecordedVia] = { 'api', 'end_user', 'portal',  }

def check_end_user_agreement_recorded_via(value: str) -> EndUserAgreementRecordedVia:
    if value in END_USER_AGREEMENT_RECORDED_VIA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_AGREEMENT_RECORDED_VIA_VALUES!r}")
