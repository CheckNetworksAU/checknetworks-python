from typing import Literal

DfvStatementCommitmentsItemKey = Literal['equivalent_service', 'keep_connected', 'reverse_urgently']

DFV_STATEMENT_COMMITMENTS_ITEM_KEY_VALUES: set[DfvStatementCommitmentsItemKey] = { 'equivalent_service', 'keep_connected', 'reverse_urgently',  }

def check_dfv_statement_commitments_item_key(value: str) -> DfvStatementCommitmentsItemKey:
    if value in DFV_STATEMENT_COMMITMENTS_ITEM_KEY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DFV_STATEMENT_COMMITMENTS_ITEM_KEY_VALUES!r}")
