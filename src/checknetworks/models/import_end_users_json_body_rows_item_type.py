from typing import Literal

ImportEndUsersJsonBodyRowsItemType = Literal['business', 'residential']

IMPORT_END_USERS_JSON_BODY_ROWS_ITEM_TYPE_VALUES: set[ImportEndUsersJsonBodyRowsItemType] = { 'business', 'residential',  }

def check_import_end_users_json_body_rows_item_type(value: str) -> ImportEndUsersJsonBodyRowsItemType:
    if value in IMPORT_END_USERS_JSON_BODY_ROWS_ITEM_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {IMPORT_END_USERS_JSON_BODY_ROWS_ITEM_TYPE_VALUES!r}")
