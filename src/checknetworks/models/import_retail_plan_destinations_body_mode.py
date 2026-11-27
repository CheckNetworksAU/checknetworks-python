from typing import Literal

ImportRetailPlanDestinationsBodyMode = Literal['merge', 'replace']

IMPORT_RETAIL_PLAN_DESTINATIONS_BODY_MODE_VALUES: set[ImportRetailPlanDestinationsBodyMode] = { 'merge', 'replace',  }

def check_import_retail_plan_destinations_body_mode(value: str) -> ImportRetailPlanDestinationsBodyMode:
    if value in IMPORT_RETAIL_PLAN_DESTINATIONS_BODY_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {IMPORT_RETAIL_PLAN_DESTINATIONS_BODY_MODE_VALUES!r}")
