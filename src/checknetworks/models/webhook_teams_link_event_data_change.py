from typing import Literal

WebhookTeamsLinkEventDataChange = Literal['inactive', 'linked', 'unlinked']

WEBHOOK_TEAMS_LINK_EVENT_DATA_CHANGE_VALUES: set[WebhookTeamsLinkEventDataChange] = { 'inactive', 'linked', 'unlinked',  }

def check_webhook_teams_link_event_data_change(value: str) -> WebhookTeamsLinkEventDataChange:
    if value in WEBHOOK_TEAMS_LINK_EVENT_DATA_CHANGE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TEAMS_LINK_EVENT_DATA_CHANGE_VALUES!r}")
