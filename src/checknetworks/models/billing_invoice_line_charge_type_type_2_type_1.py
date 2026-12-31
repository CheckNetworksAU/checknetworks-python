from typing import Literal

BillingInvoiceLineChargeTypeType2Type1 = Literal['adjustment', 'appointment', 'correction', 'dishonour', 'early_termination', 'hardware', 'late_usage', 'missed_appointment', 'other', 'port', 'setup', 'ticket']

BILLING_INVOICE_LINE_CHARGE_TYPE_TYPE_2_TYPE_1_VALUES: set[BillingInvoiceLineChargeTypeType2Type1] = { 'adjustment', 'appointment', 'correction', 'dishonour', 'early_termination', 'hardware', 'late_usage', 'missed_appointment', 'other', 'port', 'setup', 'ticket',  }

def check_billing_invoice_line_charge_type_type_2_type_1(value: str) -> BillingInvoiceLineChargeTypeType2Type1:
    if value in BILLING_INVOICE_LINE_CHARGE_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_INVOICE_LINE_CHARGE_TYPE_TYPE_2_TYPE_1_VALUES!r}")
