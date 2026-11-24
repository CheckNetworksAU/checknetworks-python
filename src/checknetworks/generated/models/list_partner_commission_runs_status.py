from typing import Literal

ListPartnerCommissionRunsStatus = Literal['draft', 'finalised', 'paid']

LIST_PARTNER_COMMISSION_RUNS_STATUS_VALUES: set[ListPartnerCommissionRunsStatus] = { 'draft', 'finalised', 'paid',  }

def check_list_partner_commission_runs_status(value: str) -> ListPartnerCommissionRunsStatus:
    if value in LIST_PARTNER_COMMISSION_RUNS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PARTNER_COMMISSION_RUNS_STATUS_VALUES!r}")
