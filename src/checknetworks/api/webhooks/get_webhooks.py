from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_webhooks_response_200 import GetWebhooksResponse200
from ...models.get_webhooks_sort import check_get_webhooks_sort
from ...models.get_webhooks_sort import GetWebhooksSort
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetWebhooksSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["page"] = page

    params["perPage"] = per_page

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/webhooks",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetWebhooksResponse200 | None:
    if response.status_code == 200:
        response_200 = GetWebhooksResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetWebhooksResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetWebhooksSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetWebhooksResponse200]:
    """ List Webhook Endpoints

     Lists your account's registered webhook endpoints, oldest first, paged like every list. `q` searches
    the URL. A key limited to one end user lists only the endpoints that end user's keys registered. Any
    other key lists only your own. `GET /end-users/{endUser}/webhooks` lists an end user's.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetWebhooksSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetWebhooksResponse200]
     """


    kwargs = _get_kwargs(
        page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetWebhooksSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetWebhooksResponse200 | None:
    """ List Webhook Endpoints

     Lists your account's registered webhook endpoints, oldest first, paged like every list. `q` searches
    the URL. A key limited to one end user lists only the endpoints that end user's keys registered. Any
    other key lists only your own. `GET /end-users/{endUser}/webhooks` lists an end user's.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetWebhooksSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetWebhooksResponse200
     """


    return sync_detailed(
        client=client,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetWebhooksSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | GetWebhooksResponse200]:
    """ List Webhook Endpoints

     Lists your account's registered webhook endpoints, oldest first, paged like every list. `q` searches
    the URL. A key limited to one end user lists only the endpoints that end user's keys registered. Any
    other key lists only your own. `GET /end-users/{endUser}/webhooks` lists an end user's.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetWebhooksSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetWebhooksResponse200]
     """


    kwargs = _get_kwargs(
        page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetWebhooksSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | GetWebhooksResponse200 | None:
    """ List Webhook Endpoints

     Lists your account's registered webhook endpoints, oldest first, paged like every list. `q` searches
    the URL. A key limited to one end user lists only the endpoints that end user's keys registered. Any
    other key lists only your own. `GET /end-users/{endUser}/webhooks` lists an end user's.

    Args:
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetWebhooksSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetWebhooksResponse200
     """


    return (await asyncio_detailed(
        client=client,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )).parsed
