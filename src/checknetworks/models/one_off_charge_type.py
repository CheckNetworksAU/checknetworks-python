from typing import Literal

OneOffChargeType = Literal['adjustment', 'appointment', 'correction', 'dishonour', 'early_termination', 'hardware', 'late_usage', 'missed_appointment', 'other', 'port', 'setup', 'ticket']

ONE_OFF_CHARGE_TYPE_VALUES: set[OneOffChargeType] = { 'adjustment', 'appointment', 'correction', 'dishonour', 'early_termination', 'hardware', 'late_usage', 'missed_appointment', 'other', 'port', 'setup', 'ticket',  }

def check_one_off_charge_type(value: str) -> OneOffChargeType:
    if value in ONE_OFF_CHARGE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ONE_OFF_CHARGE_TYPE_VALUES!r}")
