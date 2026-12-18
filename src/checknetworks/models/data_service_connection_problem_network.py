from typing import Literal

DataServiceConnectionProblemNetwork = Literal['nbn', 'opticomm']

DATA_SERVICE_CONNECTION_PROBLEM_NETWORK_VALUES: set[DataServiceConnectionProblemNetwork] = { 'nbn', 'opticomm',  }

def check_data_service_connection_problem_network(value: str) -> DataServiceConnectionProblemNetwork:
    if value in DATA_SERVICE_CONNECTION_PROBLEM_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_CONNECTION_PROBLEM_NETWORK_VALUES!r}")
