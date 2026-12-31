from typing import Literal

GetEndUserServiceChangeOptionsResponse200ResultActionsItemMode = Literal['immediate', 'request']

GET_END_USER_SERVICE_CHANGE_OPTIONS_RESPONSE_200_RESULT_ACTIONS_ITEM_MODE_VALUES: set[GetEndUserServiceChangeOptionsResponse200ResultActionsItemMode] = { 'immediate', 'request',  }

def check_get_end_user_service_change_options_response_200_result_actions_item_mode(value: str) -> GetEndUserServiceChangeOptionsResponse200ResultActionsItemMode:
    if value in GET_END_USER_SERVICE_CHANGE_OPTIONS_RESPONSE_200_RESULT_ACTIONS_ITEM_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_END_USER_SERVICE_CHANGE_OPTIONS_RESPONSE_200_RESULT_ACTIONS_ITEM_MODE_VALUES!r}")
