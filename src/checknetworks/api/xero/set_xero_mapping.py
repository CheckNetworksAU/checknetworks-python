from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_xero_mapping_body import SetXeroMappingBody
from ...models.set_xero_mapping_response_200 import SetXeroMappingResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: SetXeroMappingBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/integrations/xero/mapping",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetXeroMappingResponse200 | None:
    if response.status_code == 200:
        response_200 = SetXeroMappingResponse200.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetXeroMappingResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SetXeroMappingBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetXeroMappingResponse200]:
    """ Set Xero Mapping

     >**Required Scope(s):** integrations:update

    Chooses the accounts and tax rates your end-user documents go to, as Save
    does on Integrations → Xero in the portal. Only the mappings you send
    change. Send `null` or `""` to clear one.

    Each value must be one your chart of accounts offers for that kind of
    mapping today. See `choices` in Get Xero Mapping. We read your chart from
    Xero again first. Any other value answers `422` and nothing is saved.

    The answer is the mapping as saved, with `problems` listing what still
    stops a push. The call answers `409` while the account has no working
    Xero connection.

    Args:
        idempotency_key (str | Unset):
        body (SetXeroMappingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetXeroMappingResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: SetXeroMappingBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetXeroMappingResponse200 | None:
    """ Set Xero Mapping

     >**Required Scope(s):** integrations:update

    Chooses the accounts and tax rates your end-user documents go to, as Save
    does on Integrations → Xero in the portal. Only the mappings you send
    change. Send `null` or `""` to clear one.

    Each value must be one your chart of accounts offers for that kind of
    mapping today. See `choices` in Get Xero Mapping. We read your chart from
    Xero again first. Any other value answers `422` and nothing is saved.

    The answer is the mapping as saved, with `problems` listing what still
    stops a push. The call answers `409` while the account has no working
    Xero connection.

    Args:
        idempotency_key (str | Unset):
        body (SetXeroMappingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetXeroMappingResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SetXeroMappingBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetXeroMappingResponse200]:
    """ Set Xero Mapping

     >**Required Scope(s):** integrations:update

    Chooses the accounts and tax rates your end-user documents go to, as Save
    does on Integrations → Xero in the portal. Only the mappings you send
    change. Send `null` or `""` to clear one.

    Each value must be one your chart of accounts offers for that kind of
    mapping today. See `choices` in Get Xero Mapping. We read your chart from
    Xero again first. Any other value answers `422` and nothing is saved.

    The answer is the mapping as saved, with `problems` listing what still
    stops a push. The call answers `409` while the account has no working
    Xero connection.

    Args:
        idempotency_key (str | Unset):
        body (SetXeroMappingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetXeroMappingResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SetXeroMappingBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetXeroMappingResponse200 | None:
    """ Set Xero Mapping

     >**Required Scope(s):** integrations:update

    Chooses the accounts and tax rates your end-user documents go to, as Save
    does on Integrations → Xero in the portal. Only the mappings you send
    change. Send `null` or `""` to clear one.

    Each value must be one your chart of accounts offers for that kind of
    mapping today. See `choices` in Get Xero Mapping. We read your chart from
    Xero again first. Any other value answers `422` and nothing is saved.

    The answer is the mapping as saved, with `problems` listing what still
    stops a push. The call answers `409` while the account has no working
    Xero connection.

    Args:
        idempotency_key (str | Unset):
        body (SetXeroMappingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetXeroMappingResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
