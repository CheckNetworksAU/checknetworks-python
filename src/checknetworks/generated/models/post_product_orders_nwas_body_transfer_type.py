from typing import Literal

PostProductOrdersNwasBodyTransferType = Literal['Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal']

POST_PRODUCT_ORDERS_NWAS_BODY_TRANSFER_TYPE_VALUES: set[PostProductOrdersNwasBodyTransferType] = { 'Connect Outstanding', 'Service Transfer', 'Service Transfer Reversal',  }

def check_post_product_orders_nwas_body_transfer_type(value: str) -> PostProductOrdersNwasBodyTransferType:
    if value in POST_PRODUCT_ORDERS_NWAS_BODY_TRANSFER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_PRODUCT_ORDERS_NWAS_BODY_TRANSFER_TYPE_VALUES!r}")
