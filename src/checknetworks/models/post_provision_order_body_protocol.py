from typing import Literal

PostProvisionOrderBodyProtocol = Literal['IPoE', 'PPPoE']

POST_PROVISION_ORDER_BODY_PROTOCOL_VALUES: set[PostProvisionOrderBodyProtocol] = { 'IPoE', 'PPPoE',  }

def check_post_provision_order_body_protocol(value: str) -> PostProvisionOrderBodyProtocol:
    if value in POST_PROVISION_ORDER_BODY_PROTOCOL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PROVISION_ORDER_BODY_PROTOCOL_VALUES!r}")
