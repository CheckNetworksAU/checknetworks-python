from typing import Literal

WebhookRealmEventEventType = Literal['data.realm.approved', 'data.realm.rejected']

WEBHOOK_REALM_EVENT_EVENT_TYPE_VALUES: set[WebhookRealmEventEventType] = { 'data.realm.approved', 'data.realm.rejected',  }

def check_webhook_realm_event_event_type(value: str) -> WebhookRealmEventEventType:
    if value in WEBHOOK_REALM_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_REALM_EVENT_EVENT_TYPE_VALUES!r}")
