from typing import Literal

PostDataServicesAssignResponse200ResultItemsItemResult = Literal['assigned', 'notFound', 'unchanged']

POST_DATA_SERVICES_ASSIGN_RESPONSE_200_RESULT_ITEMS_ITEM_RESULT_VALUES: set[PostDataServicesAssignResponse200ResultItemsItemResult] = { 'assigned', 'notFound', 'unchanged',  }

def check_post_data_services_assign_response_200_result_items_item_result(value: str) -> PostDataServicesAssignResponse200ResultItemsItemResult:
    if value in POST_DATA_SERVICES_ASSIGN_RESPONSE_200_RESULT_ITEMS_ITEM_RESULT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICES_ASSIGN_RESPONSE_200_RESULT_ITEMS_ITEM_RESULT_VALUES!r}")
