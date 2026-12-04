from typing import Literal

DataServiceUsageNoticesItemTier = Literal[50, 85, 100]

DATA_SERVICE_USAGE_NOTICES_ITEM_TIER_VALUES: set[DataServiceUsageNoticesItemTier] = { 50, 85, 100,  }

def check_data_service_usage_notices_item_tier(value: int) -> DataServiceUsageNoticesItemTier:
    if value in DATA_SERVICE_USAGE_NOTICES_ITEM_TIER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_USAGE_NOTICES_ITEM_TIER_VALUES!r}")
