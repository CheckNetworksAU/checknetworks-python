from typing import Literal

RelatedCellGroupOverallStatus = Literal['Issue Detected', 'No Issue Detected', 'Potential Issue Detected']

RELATED_CELL_GROUP_OVERALL_STATUS_VALUES: set[RelatedCellGroupOverallStatus] = { 'Issue Detected', 'No Issue Detected', 'Potential Issue Detected',  }

def check_related_cell_group_overall_status(value: str) -> RelatedCellGroupOverallStatus:
    if value in RELATED_CELL_GROUP_OVERALL_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RELATED_CELL_GROUP_OVERALL_STATUS_VALUES!r}")
