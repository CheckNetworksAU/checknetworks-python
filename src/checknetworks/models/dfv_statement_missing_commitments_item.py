from typing import Literal

DfvStatementMissingCommitmentsItem = Literal['equivalent_service', 'keep_connected', 'reverse_urgently']

DFV_STATEMENT_MISSING_COMMITMENTS_ITEM_VALUES: set[DfvStatementMissingCommitmentsItem] = { 'equivalent_service', 'keep_connected', 'reverse_urgently',  }

def check_dfv_statement_missing_commitments_item(value: str) -> DfvStatementMissingCommitmentsItem:
    if value in DFV_STATEMENT_MISSING_COMMITMENTS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DFV_STATEMENT_MISSING_COMMITMENTS_ITEM_VALUES!r}")
