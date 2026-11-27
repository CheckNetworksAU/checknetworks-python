from typing import Literal

EndUserImportDetailRowsItemOutcome = Literal['created', 'failed', 'skipped']

END_USER_IMPORT_DETAIL_ROWS_ITEM_OUTCOME_VALUES: set[EndUserImportDetailRowsItemOutcome] = { 'created', 'failed', 'skipped',  }

def check_end_user_import_detail_rows_item_outcome(value: str) -> EndUserImportDetailRowsItemOutcome:
    if value in END_USER_IMPORT_DETAIL_ROWS_ITEM_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_IMPORT_DETAIL_ROWS_ITEM_OUTCOME_VALUES!r}")
