from typing import Literal

GetAccountUsageResponse200ResultGroupsItemGroup = Literal['data', 'other', 'platform', 'voice']

GET_ACCOUNT_USAGE_RESPONSE_200_RESULT_GROUPS_ITEM_GROUP_VALUES: set[GetAccountUsageResponse200ResultGroupsItemGroup] = { 'data', 'other', 'platform', 'voice',  }

def check_get_account_usage_response_200_result_groups_item_group(value: str) -> GetAccountUsageResponse200ResultGroupsItemGroup:
    if value in GET_ACCOUNT_USAGE_RESPONSE_200_RESULT_GROUPS_ITEM_GROUP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_USAGE_RESPONSE_200_RESULT_GROUPS_ITEM_GROUP_VALUES!r}")
