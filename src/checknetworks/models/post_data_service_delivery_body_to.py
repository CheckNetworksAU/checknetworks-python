from typing import Literal

PostDataServiceDeliveryBodyTo = Literal['internet', 'layer2', 'network']

POST_DATA_SERVICE_DELIVERY_BODY_TO_VALUES: set[PostDataServiceDeliveryBodyTo] = { 'internet', 'layer2', 'network',  }

def check_post_data_service_delivery_body_to(value: str) -> PostDataServiceDeliveryBodyTo:
    if value in POST_DATA_SERVICE_DELIVERY_BODY_TO_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICE_DELIVERY_BODY_TO_VALUES!r}")
