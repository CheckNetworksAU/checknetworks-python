from typing import Literal

PartnerPermissionsItem = Literal['decide_hardship', 'edit_safety', 'listen_recordings', 'manage_credit', 'manage_logins', 'manage_pricing', 'manage_representatives', 'view_commission_estimate', 'view_invoices']

PARTNER_PERMISSIONS_ITEM_VALUES: set[PartnerPermissionsItem] = { 'decide_hardship', 'edit_safety', 'listen_recordings', 'manage_credit', 'manage_logins', 'manage_pricing', 'manage_representatives', 'view_commission_estimate', 'view_invoices',  }

def check_partner_permissions_item(value: str) -> PartnerPermissionsItem:
    if value in PARTNER_PERMISSIONS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PARTNER_PERMISSIONS_ITEM_VALUES!r}")
