from typing import Literal

GetWebhooksSort = Literal['-createdAt', '-url', 'createdAt', 'url']

GET_WEBHOOKS_SORT_VALUES: set[GetWebhooksSort] = { '-createdAt', '-url', 'createdAt', 'url',  }

def check_get_webhooks_sort(value: str) -> GetWebhooksSort:
    if value in GET_WEBHOOKS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_WEBHOOKS_SORT_VALUES!r}")
