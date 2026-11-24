from typing import Literal

ListPortsNeedsAttention = Literal['false', 'true']

LIST_PORTS_NEEDS_ATTENTION_VALUES: set[ListPortsNeedsAttention] = { 'false', 'true',  }

def check_list_ports_needs_attention(value: str) -> ListPortsNeedsAttention:
    if value in LIST_PORTS_NEEDS_ATTENTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PORTS_NEEDS_ATTENTION_VALUES!r}")
