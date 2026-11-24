from typing import Literal

PostOpticommProvisionOrderBodyProtocol = Literal['IPoE', 'PPPoE']

POST_OPTICOMM_PROVISION_ORDER_BODY_PROTOCOL_VALUES: set[PostOpticommProvisionOrderBodyProtocol] = { 'IPoE', 'PPPoE',  }

def check_post_opticomm_provision_order_body_protocol(value: str) -> PostOpticommProvisionOrderBodyProtocol:
    if value in POST_OPTICOMM_PROVISION_ORDER_BODY_PROTOCOL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_PROVISION_ORDER_BODY_PROTOCOL_VALUES!r}")
