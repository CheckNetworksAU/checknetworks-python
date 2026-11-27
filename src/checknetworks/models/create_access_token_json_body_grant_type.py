from typing import Literal

CreateAccessTokenJsonBodyGrantType = Literal['authorization_code', 'client_credentials', 'refresh_token']

CREATE_ACCESS_TOKEN_JSON_BODY_GRANT_TYPE_VALUES: set[CreateAccessTokenJsonBodyGrantType] = { 'authorization_code', 'client_credentials', 'refresh_token',  }

def check_create_access_token_json_body_grant_type(value: str) -> CreateAccessTokenJsonBodyGrantType:
    if value in CREATE_ACCESS_TOKEN_JSON_BODY_GRANT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ACCESS_TOKEN_JSON_BODY_GRANT_TYPE_VALUES!r}")
