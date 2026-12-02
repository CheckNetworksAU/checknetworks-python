from typing import Literal

ConnectionDetailsDtmfMode = Literal['inband', 'rfc2833']

CONNECTION_DETAILS_DTMF_MODE_VALUES: set[ConnectionDetailsDtmfMode] = { 'inband', 'rfc2833',  }

def check_connection_details_dtmf_mode(value: str) -> ConnectionDetailsDtmfMode:
    if value in CONNECTION_DETAILS_DTMF_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONNECTION_DETAILS_DTMF_MODE_VALUES!r}")
