from typing import Literal

ListPortsFormat = Literal['csv', 'ndjson']

LIST_PORTS_FORMAT_VALUES: set[ListPortsFormat] = { 'csv', 'ndjson',  }

def check_list_ports_format(value: str) -> ListPortsFormat:
    if value in LIST_PORTS_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PORTS_FORMAT_VALUES!r}")
