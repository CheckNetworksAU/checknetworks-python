from typing import Literal

CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType2Type1 = Literal['callBack', 'existingContact', 'oneTimeCode', 'other', 'photoId']

CREATE_DATA_SQ_BATCH_BODY_ROWS_ITEM_TRANSFER_AUTHORITY_TYPE_0_VERIFIED_BY_TYPE_2_TYPE_1_VALUES: set[CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType2Type1] = { 'callBack', 'existingContact', 'oneTimeCode', 'other', 'photoId',  }

def check_create_data_sq_batch_body_rows_item_transfer_authority_type_0_verified_by_type_2_type_1(value: str) -> CreateDataSqBatchBodyRowsItemTransferAuthorityType0VerifiedByType2Type1:
    if value in CREATE_DATA_SQ_BATCH_BODY_ROWS_ITEM_TRANSFER_AUTHORITY_TYPE_0_VERIFIED_BY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_DATA_SQ_BATCH_BODY_ROWS_ITEM_TRANSFER_AUTHORITY_TYPE_0_VERIFIED_BY_TYPE_2_TYPE_1_VALUES!r}")
