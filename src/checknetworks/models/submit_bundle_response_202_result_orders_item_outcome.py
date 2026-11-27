from typing import Literal

SubmitBundleResponse202ResultOrdersItemOutcome = Literal['placed', 'refused', 'scheduled', 'submitted']

SUBMIT_BUNDLE_RESPONSE_202_RESULT_ORDERS_ITEM_OUTCOME_VALUES: set[SubmitBundleResponse202ResultOrdersItemOutcome] = { 'placed', 'refused', 'scheduled', 'submitted',  }

def check_submit_bundle_response_202_result_orders_item_outcome(value: str) -> SubmitBundleResponse202ResultOrdersItemOutcome:
    if value in SUBMIT_BUNDLE_RESPONSE_202_RESULT_ORDERS_ITEM_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUBMIT_BUNDLE_RESPONSE_202_RESULT_ORDERS_ITEM_OUTCOME_VALUES!r}")
