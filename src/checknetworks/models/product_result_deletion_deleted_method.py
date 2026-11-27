from typing import Literal

ProductResultDeletionDeletedMethod = Literal['Cancellation', 'Disconnect', 'Rejection', 'Service Transfer', 'Service Transfer Reversal', 'Unknown']

PRODUCT_RESULT_DELETION_DELETED_METHOD_VALUES: set[ProductResultDeletionDeletedMethod] = { 'Cancellation', 'Disconnect', 'Rejection', 'Service Transfer', 'Service Transfer Reversal', 'Unknown',  }

def check_product_result_deletion_deleted_method(value: str) -> ProductResultDeletionDeletedMethod:
    if value in PRODUCT_RESULT_DELETION_DELETED_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_RESULT_DELETION_DELETED_METHOD_VALUES!r}")
