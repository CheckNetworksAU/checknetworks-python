from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.put_data_service_tags_body import PutDataServiceTagsBody
from ...models.put_data_service_tags_response_200 import PutDataServiceTagsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    body: PutDataServiceTagsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/data/services/{ref}/tags".format(ref=quote(str(ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PutDataServiceTagsResponse200 | None:
    if response.status_code == 200:
        response_200 = PutDataServiceTagsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PutDataServiceTagsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PutDataServiceTagsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutDataServiceTagsResponse200]:
    """ Set a Service's Tags

     Sets your own tags on the service. Use them to map it to your sites, cost
    centres or customers. The list you send replaces the whole list, and
    `[]` clears it. Filter the services and orders lists by tag with `tag`.

    We trim each tag. A tag is at most 255 characters, and case does not
    matter when we match it. `Brisbane Office` and `brisbane office` are one
    tag, kept as first written. A service carries at most 20. Anything else
    is `422`.

    Tags you send with POST /data/orders carry over to the service the order
    builds.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PutDataServiceTagsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutDataServiceTagsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PutDataServiceTagsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutDataServiceTagsResponse200 | None:
    """ Set a Service's Tags

     Sets your own tags on the service. Use them to map it to your sites, cost
    centres or customers. The list you send replaces the whole list, and
    `[]` clears it. Filter the services and orders lists by tag with `tag`.

    We trim each tag. A tag is at most 255 characters, and case does not
    matter when we match it. `Brisbane Office` and `brisbane office` are one
    tag, kept as first written. A service carries at most 20. Anything else
    is `422`.

    Tags you send with POST /data/orders carry over to the service the order
    builds.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PutDataServiceTagsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutDataServiceTagsResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PutDataServiceTagsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutDataServiceTagsResponse200]:
    """ Set a Service's Tags

     Sets your own tags on the service. Use them to map it to your sites, cost
    centres or customers. The list you send replaces the whole list, and
    `[]` clears it. Filter the services and orders lists by tag with `tag`.

    We trim each tag. A tag is at most 255 characters, and case does not
    matter when we match it. `Brisbane Office` and `brisbane office` are one
    tag, kept as first written. A service carries at most 20. Anything else
    is `422`.

    Tags you send with POST /data/orders carry over to the service the order
    builds.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PutDataServiceTagsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutDataServiceTagsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PutDataServiceTagsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutDataServiceTagsResponse200 | None:
    """ Set a Service's Tags

     Sets your own tags on the service. Use them to map it to your sites, cost
    centres or customers. The list you send replaces the whole list, and
    `[]` clears it. Filter the services and orders lists by tag with `tag`.

    We trim each tag. A tag is at most 255 characters, and case does not
    matter when we match it. `Brisbane Office` and `brisbane office` are one
    tag, kept as first written. A service carries at most 20. Anything else
    is `422`.

    Tags you send with POST /data/orders carry over to the service the order
    builds.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PutDataServiceTagsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutDataServiceTagsResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
