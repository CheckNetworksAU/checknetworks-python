from typing import Literal

PostOpticommProvisionOrderBodyIpv6Method = Literal['DHCPv6', 'Disabled']

POST_OPTICOMM_PROVISION_ORDER_BODY_IPV_6_METHOD_VALUES: set[PostOpticommProvisionOrderBodyIpv6Method] = { 'DHCPv6', 'Disabled',  }

def check_post_opticomm_provision_order_body_ipv_6_method(value: str) -> PostOpticommProvisionOrderBodyIpv6Method:
    if value in POST_OPTICOMM_PROVISION_ORDER_BODY_IPV_6_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_PROVISION_ORDER_BODY_IPV_6_METHOD_VALUES!r}")
