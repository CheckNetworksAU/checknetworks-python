from typing import Literal

EnterpriseEthernetBuildCostApprovalCurrency = Literal['AUD']

ENTERPRISE_ETHERNET_BUILD_COST_APPROVAL_CURRENCY_VALUES: set[EnterpriseEthernetBuildCostApprovalCurrency] = { 'AUD',  }

def check_enterprise_ethernet_build_cost_approval_currency(value: str) -> EnterpriseEthernetBuildCostApprovalCurrency:
    if value in ENTERPRISE_ETHERNET_BUILD_COST_APPROVAL_CURRENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_BUILD_COST_APPROVAL_CURRENCY_VALUES!r}")
