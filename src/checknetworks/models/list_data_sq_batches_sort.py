from typing import Literal

ListDataSqBatchesSort = Literal['-createdAt', '-updatedAt', 'createdAt', 'updatedAt']

LIST_DATA_SQ_BATCHES_SORT_VALUES: set[ListDataSqBatchesSort] = { '-createdAt', '-updatedAt', 'createdAt', 'updatedAt',  }

def check_list_data_sq_batches_sort(value: str) -> ListDataSqBatchesSort:
    if value in LIST_DATA_SQ_BATCHES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_DATA_SQ_BATCHES_SORT_VALUES!r}")
