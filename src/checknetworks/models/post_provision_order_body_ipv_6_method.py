from typing import Literal

PostProvisionOrderBodyIpv6Method = Literal['DHCPv6', 'Disabled']

POST_PROVISION_ORDER_BODY_IPV_6_METHOD_VALUES: set[PostProvisionOrderBodyIpv6Method] = { 'DHCPv6', 'Disabled',  }

def check_post_provision_order_body_ipv_6_method(value: str) -> PostProvisionOrderBodyIpv6Method:
    if value in POST_PROVISION_ORDER_BODY_IPV_6_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PROVISION_ORDER_BODY_IPV_6_METHOD_VALUES!r}")
