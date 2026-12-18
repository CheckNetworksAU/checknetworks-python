from typing import Literal

PostDataProvisioningPppoeBodyIpv4TypeType3Type1 = Literal['cgnat', 'dynamic', 'static']

POST_DATA_PROVISIONING_PPPOE_BODY_IPV_4_TYPE_TYPE_3_TYPE_1_VALUES: set[PostDataProvisioningPppoeBodyIpv4TypeType3Type1] = { 'cgnat', 'dynamic', 'static',  }

def check_post_data_provisioning_pppoe_body_ipv_4_type_type_3_type_1(value: str) -> PostDataProvisioningPppoeBodyIpv4TypeType3Type1:
    if value in POST_DATA_PROVISIONING_PPPOE_BODY_IPV_4_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_PROVISIONING_PPPOE_BODY_IPV_4_TYPE_TYPE_3_TYPE_1_VALUES!r}")
