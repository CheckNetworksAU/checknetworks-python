from typing import Literal

BillingAndSpendingSectionsItemField = Literal['billingPeriod', 'charges', 'contact', 'delivery', 'limits', 'overdue', 'partPayment', 'paying', 'spending', 'troublePaying']

BILLING_AND_SPENDING_SECTIONS_ITEM_FIELD_VALUES: set[BillingAndSpendingSectionsItemField] = { 'billingPeriod', 'charges', 'contact', 'delivery', 'limits', 'overdue', 'partPayment', 'paying', 'spending', 'troublePaying',  }

def check_billing_and_spending_sections_item_field(value: str) -> BillingAndSpendingSectionsItemField:
    if value in BILLING_AND_SPENDING_SECTIONS_ITEM_FIELD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_AND_SPENDING_SECTIONS_ITEM_FIELD_VALUES!r}")
