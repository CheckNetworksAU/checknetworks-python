from typing import Literal

ProductRelatedOrderStatus = Literal['Accepted', 'Acknowledged', 'Cancelled', 'Complete', 'Error', 'InProgress', 'PendingReview', 'Rejected']

PRODUCT_RELATED_ORDER_STATUS_VALUES: set[ProductRelatedOrderStatus] = { 'Accepted', 'Acknowledged', 'Cancelled', 'Complete', 'Error', 'InProgress', 'PendingReview', 'Rejected',  }

def check_product_related_order_status(value: str) -> ProductRelatedOrderStatus:
    if value in PRODUCT_RELATED_ORDER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_RELATED_ORDER_STATUS_VALUES!r}")
