from typing import Literal

PostDataServiceRouterActionBodyAction = Literal['factory_reset', 'firmware', 'reboot']

POST_DATA_SERVICE_ROUTER_ACTION_BODY_ACTION_VALUES: set[PostDataServiceRouterActionBodyAction] = { 'factory_reset', 'firmware', 'reboot',  }

def check_post_data_service_router_action_body_action(value: str) -> PostDataServiceRouterActionBodyAction:
    if value in POST_DATA_SERVICE_ROUTER_ACTION_BODY_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICE_ROUTER_ACTION_BODY_ACTION_VALUES!r}")
