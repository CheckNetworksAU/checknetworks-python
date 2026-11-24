from typing import Literal

GetWebhookDeliveriesSort = Literal['-createdAt', '-lastAttemptAt', 'createdAt', 'lastAttemptAt']

GET_WEBHOOK_DELIVERIES_SORT_VALUES: set[GetWebhookDeliveriesSort] = { '-createdAt', '-lastAttemptAt', 'createdAt', 'lastAttemptAt',  }

def check_get_webhook_deliveries_sort(value: str) -> GetWebhookDeliveriesSort:
    if value in GET_WEBHOOK_DELIVERIES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_WEBHOOK_DELIVERIES_SORT_VALUES!r}")
