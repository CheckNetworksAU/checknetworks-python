from typing import Literal

WebhookTeamsLinkEventEventType = Literal['number.teamsLinkChanged']

WEBHOOK_TEAMS_LINK_EVENT_EVENT_TYPE_VALUES: set[WebhookTeamsLinkEventEventType] = { 'number.teamsLinkChanged',  }

def check_webhook_teams_link_event_event_type(value: str) -> WebhookTeamsLinkEventEventType:
    if value in WEBHOOK_TEAMS_LINK_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TEAMS_LINK_EVENT_EVENT_TYPE_VALUES!r}")
