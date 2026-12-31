from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.reword_retail_notice_body import RewordRetailNoticeBody
from ...models.reword_retail_notice_response_200 import RewordRetailNoticeResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    key: str,
    *,
    body: RewordRetailNoticeBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    json_brand: str | Unset = UNSET
    if not isinstance(brand, Unset):
        json_brand = str(brand)
    params["brand"] = json_brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/retail/notices/{key}".format(key=quote(str(key), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RewordRetailNoticeResponse200 | None:
    if response.status_code == 200:
        response_200 = RewordRetailNoticeResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RewordRetailNoticeResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    key: str,
    *,
    client: AuthenticatedClient,
    body: RewordRetailNoticeBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RewordRetailNoticeResponse200]:
    """ Reword Notice

     >**Required Scope(s):** retail:update

    Saves your own subject and body, in Markdown, for a notice. We check the
    wording as the portal does. A 422 lists each problem. The wording is
    refused when it does any of these:

    - It drops a placeholder in `requiredContent`.
    - It uses a placeholder the notice does not offer.
    - It types a working-days timeframe as text where the notice has a
      placeholder for it.

    We add a notice's statutory footer on every send. You cannot change it. To
    test a notice, send it to yourself from the portal.

    Args:
        key (str):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (RewordRetailNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RewordRetailNoticeResponse200]
     """


    kwargs = _get_kwargs(
        key=key,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    key: str,
    *,
    client: AuthenticatedClient,
    body: RewordRetailNoticeBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | RewordRetailNoticeResponse200 | None:
    """ Reword Notice

     >**Required Scope(s):** retail:update

    Saves your own subject and body, in Markdown, for a notice. We check the
    wording as the portal does. A 422 lists each problem. The wording is
    refused when it does any of these:

    - It drops a placeholder in `requiredContent`.
    - It uses a placeholder the notice does not offer.
    - It types a working-days timeframe as text where the notice has a
      placeholder for it.

    We add a notice's statutory footer on every send. You cannot change it. To
    test a notice, send it to yourself from the portal.

    Args:
        key (str):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (RewordRetailNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RewordRetailNoticeResponse200
     """


    return sync_detailed(
        key=key,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    key: str,
    *,
    client: AuthenticatedClient,
    body: RewordRetailNoticeBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RewordRetailNoticeResponse200]:
    """ Reword Notice

     >**Required Scope(s):** retail:update

    Saves your own subject and body, in Markdown, for a notice. We check the
    wording as the portal does. A 422 lists each problem. The wording is
    refused when it does any of these:

    - It drops a placeholder in `requiredContent`.
    - It uses a placeholder the notice does not offer.
    - It types a working-days timeframe as text where the notice has a
      placeholder for it.

    We add a notice's statutory footer on every send. You cannot change it. To
    test a notice, send it to yourself from the portal.

    Args:
        key (str):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (RewordRetailNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RewordRetailNoticeResponse200]
     """


    kwargs = _get_kwargs(
        key=key,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    key: str,
    *,
    client: AuthenticatedClient,
    body: RewordRetailNoticeBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | RewordRetailNoticeResponse200 | None:
    """ Reword Notice

     >**Required Scope(s):** retail:update

    Saves your own subject and body, in Markdown, for a notice. We check the
    wording as the portal does. A 422 lists each problem. The wording is
    refused when it does any of these:

    - It drops a placeholder in `requiredContent`.
    - It uses a placeholder the notice does not offer.
    - It types a working-days timeframe as text where the notice has a
      placeholder for it.

    We add a notice's statutory footer on every send. You cannot change it. To
    test a notice, send it to yourself from the portal.

    Args:
        key (str):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (RewordRetailNoticeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RewordRetailNoticeResponse200
     """


    return (await asyncio_detailed(
        key=key,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
