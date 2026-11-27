from typing import Literal

GetAllWebhookDeliveriesSort = Literal['-createdAt', '-lastAttemptAt', 'createdAt', 'lastAttemptAt']

GET_ALL_WEBHOOK_DELIVERIES_SORT_VALUES: set[GetAllWebhookDeliveriesSort] = { '-createdAt', '-lastAttemptAt', 'createdAt', 'lastAttemptAt',  }

def check_get_all_webhook_deliveries_sort(value: str) -> GetAllWebhookDeliveriesSort:
    if value in GET_ALL_WEBHOOK_DELIVERIES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_WEBHOOK_DELIVERIES_SORT_VALUES!r}")
