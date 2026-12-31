from typing import Literal

PostDataProvisioningIpoeBodyRoutedPrefixesItem = Literal[27, 28, 29, 30, 32]

POST_DATA_PROVISIONING_IPOE_BODY_ROUTED_PREFIXES_ITEM_VALUES: set[PostDataProvisioningIpoeBodyRoutedPrefixesItem] = { 27, 28, 29, 30, 32,  }

def check_post_data_provisioning_ipoe_body_routed_prefixes_item(value: int) -> PostDataProvisioningIpoeBodyRoutedPrefixesItem:
    if value in POST_DATA_PROVISIONING_IPOE_BODY_ROUTED_PREFIXES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_PROVISIONING_IPOE_BODY_ROUTED_PREFIXES_ITEM_VALUES!r}")
