from typing import Literal

PartnerCommissionRunStatus = Literal['draft', 'finalised', 'paid']

PARTNER_COMMISSION_RUN_STATUS_VALUES: set[PartnerCommissionRunStatus] = { 'draft', 'finalised', 'paid',  }

def check_partner_commission_run_status(value: str) -> PartnerCommissionRunStatus:
    if value in PARTNER_COMMISSION_RUN_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PARTNER_COMMISSION_RUN_STATUS_VALUES!r}")
