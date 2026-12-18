from typing import Literal

DataProbeResultKind = Literal['ping', 'traceroute']

DATA_PROBE_RESULT_KIND_VALUES: set[DataProbeResultKind] = { 'ping', 'traceroute',  }

def check_data_probe_result_kind(value: str) -> DataProbeResultKind:
    if value in DATA_PROBE_RESULT_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_PROBE_RESULT_KIND_VALUES!r}")
