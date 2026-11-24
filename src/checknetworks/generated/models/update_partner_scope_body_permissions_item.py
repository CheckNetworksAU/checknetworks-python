from typing import Literal

UpdatePartnerScopeBodyPermissionsItem = Literal['decide_hardship', 'edit_safety', 'listen_recordings', 'manage_credit', 'manage_logins', 'manage_pricing', 'manage_representatives', 'view_commission_estimate', 'view_invoices']

UPDATE_PARTNER_SCOPE_BODY_PERMISSIONS_ITEM_VALUES: set[UpdatePartnerScopeBodyPermissionsItem] = { 'decide_hardship', 'edit_safety', 'listen_recordings', 'manage_credit', 'manage_logins', 'manage_pricing', 'manage_representatives', 'view_commission_estimate', 'view_invoices',  }

def check_update_partner_scope_body_permissions_item(value: str) -> UpdatePartnerScopeBodyPermissionsItem:
    if value in UPDATE_PARTNER_SCOPE_BODY_PERMISSIONS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_PARTNER_SCOPE_BODY_PERMISSIONS_ITEM_VALUES!r}")
