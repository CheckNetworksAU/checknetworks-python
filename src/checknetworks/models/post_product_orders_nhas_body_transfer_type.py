from typing import Literal

PostProductOrdersNhasBodyTransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

POST_PRODUCT_ORDERS_NHAS_BODY_TRANSFER_TYPE_VALUES: set[PostProductOrdersNhasBodyTransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_post_product_orders_nhas_body_transfer_type(value: str) -> PostProductOrdersNhasBodyTransferType:
    if value in POST_PRODUCT_ORDERS_NHAS_BODY_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NHAS_BODY_TRANSFER_TYPE_VALUES!r}")
