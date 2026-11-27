from typing import Literal

CreateAccessTokenDataBodyGrantType = Literal['authorization_code', 'client_credentials', 'refresh_token']

CREATE_ACCESS_TOKEN_DATA_BODY_GRANT_TYPE_VALUES: set[CreateAccessTokenDataBodyGrantType] = { 'authorization_code', 'client_credentials', 'refresh_token',  }

def check_create_access_token_data_body_grant_type(value: str) -> CreateAccessTokenDataBodyGrantType:
    if value in CREATE_ACCESS_TOKEN_DATA_BODY_GRANT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ACCESS_TOKEN_DATA_BODY_GRANT_TYPE_VALUES!r}")
