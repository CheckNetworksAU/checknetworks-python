from typing import Literal

HealthCategoryItemStatusType3Type1 = Literal['Amber', 'Green', 'Grey', 'Red']

HEALTH_CATEGORY_ITEM_STATUS_TYPE_3_TYPE_1_VALUES: set[HealthCategoryItemStatusType3Type1] = { 'Amber', 'Green', 'Grey', 'Red',  }

def check_health_category_item_status_type_3_type_1(value: str) -> HealthCategoryItemStatusType3Type1:
    if value in HEALTH_CATEGORY_ITEM_STATUS_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HEALTH_CATEGORY_ITEM_STATUS_TYPE_3_TYPE_1_VALUES!r}")
