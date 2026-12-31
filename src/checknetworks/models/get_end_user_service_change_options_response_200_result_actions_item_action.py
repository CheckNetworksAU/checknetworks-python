from typing import Literal

GetEndUserServiceChangeOptionsResponse200ResultActionsItemAction = Literal['add_service', 'cancel', 'change_plan', 'move_address']

GET_END_USER_SERVICE_CHANGE_OPTIONS_RESPONSE_200_RESULT_ACTIONS_ITEM_ACTION_VALUES: set[GetEndUserServiceChangeOptionsResponse200ResultActionsItemAction] = { 'add_service', 'cancel', 'change_plan', 'move_address',  }

def check_get_end_user_service_change_options_response_200_result_actions_item_action(value: str) -> GetEndUserServiceChangeOptionsResponse200ResultActionsItemAction:
    if value in GET_END_USER_SERVICE_CHANGE_OPTIONS_RESPONSE_200_RESULT_ACTIONS_ITEM_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_END_USER_SERVICE_CHANGE_OPTIONS_RESPONSE_200_RESULT_ACTIONS_ITEM_ACTION_VALUES!r}")
