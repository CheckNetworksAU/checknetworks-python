from typing import Literal

EnterpriseEthernetBuildCostApprovalStatus = Literal['Approved', 'Declined', 'Expired', 'Pending']

ENTERPRISE_ETHERNET_BUILD_COST_APPROVAL_STATUS_VALUES: set[EnterpriseEthernetBuildCostApprovalStatus] = { 'Approved', 'Declined', 'Expired', 'Pending',  }

def check_enterprise_ethernet_build_cost_approval_status(value: str) -> EnterpriseEthernetBuildCostApprovalStatus:
    if value in ENTERPRISE_ETHERNET_BUILD_COST_APPROVAL_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_BUILD_COST_APPROVAL_STATUS_VALUES!r}")
