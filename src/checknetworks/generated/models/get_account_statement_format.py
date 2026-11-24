from typing import Literal

GetAccountStatementFormat = Literal['csv']

GET_ACCOUNT_STATEMENT_FORMAT_VALUES: set[GetAccountStatementFormat] = { 'csv',  }

def check_get_account_statement_format(value: str) -> GetAccountStatementFormat:
    if value in GET_ACCOUNT_STATEMENT_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ACCOUNT_STATEMENT_FORMAT_VALUES!r}")
