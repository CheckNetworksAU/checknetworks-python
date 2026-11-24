from typing import Literal

DataOrderCreateInstall = Literal['additional', 'existing', 'fibreUplift', 'new']

DATA_ORDER_CREATE_INSTALL_VALUES: set[DataOrderCreateInstall] = { 'additional', 'existing', 'fibreUplift', 'new',  }

def check_data_order_create_install(value: str) -> DataOrderCreateInstall:
    if value in DATA_ORDER_CREATE_INSTALL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_ORDER_CREATE_INSTALL_VALUES!r}")
