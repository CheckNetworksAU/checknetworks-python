from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.show_transit_bgp_password_response_200 import ShowTransitBgpPasswordResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    service_number: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/transit/services/{service_number}/bgp-password".format(service_number=quote(str(service_number), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ShowTransitBgpPasswordResponse200 | None:
    if response.status_code == 200:
        response_200 = ShowTransitBgpPasswordResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ShowTransitBgpPasswordResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ShowTransitBgpPasswordResponse200]:
    """ Show a BGP Session Password

     >**Required Scope(s):** secrets:read

    The BGP session's password (TCP MD5), the one time it is shown, as Show
    password on the portal's service page. We record when it was shown, and
    `GET /transit/services/{serviceNumber}/bgp-session` then answers
    `passwordShownAt`. Store it as you would any secret.

    Asked again, or for a session with no password, the answer is `409`
    with the reason. Contact us for a new password.

    Args:
        service_number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ShowTransitBgpPasswordResponse200]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    service_number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | ShowTransitBgpPasswordResponse200 | None:
    """ Show a BGP Session Password

     >**Required Scope(s):** secrets:read

    The BGP session's password (TCP MD5), the one time it is shown, as Show
    password on the portal's service page. We record when it was shown, and
    `GET /transit/services/{serviceNumber}/bgp-session` then answers
    `passwordShownAt`. Store it as you would any secret.

    Asked again, or for a session with no password, the answer is `409`
    with the reason. Contact us for a new password.

    Args:
        service_number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ShowTransitBgpPasswordResponse200
     """


    return sync_detailed(
        service_number=service_number,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    service_number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ShowTransitBgpPasswordResponse200]:
    """ Show a BGP Session Password

     >**Required Scope(s):** secrets:read

    The BGP session's password (TCP MD5), the one time it is shown, as Show
    password on the portal's service page. We record when it was shown, and
    `GET /transit/services/{serviceNumber}/bgp-session` then answers
    `passwordShownAt`. Store it as you would any secret.

    Asked again, or for a session with no password, the answer is `409`
    with the reason. Contact us for a new password.

    Args:
        service_number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ShowTransitBgpPasswordResponse200]
     """


    kwargs = _get_kwargs(
        service_number=service_number,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    service_number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | ShowTransitBgpPasswordResponse200 | None:
    """ Show a BGP Session Password

     >**Required Scope(s):** secrets:read

    The BGP session's password (TCP MD5), the one time it is shown, as Show
    password on the portal's service page. We record when it was shown, and
    `GET /transit/services/{serviceNumber}/bgp-session` then answers
    `passwordShownAt`. Store it as you would any secret.

    Asked again, or for a session with no password, the answer is `409`
    with the reason. Contact us for a new password.

    Args:
        service_number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ShowTransitBgpPasswordResponse200
     """


    return (await asyncio_detailed(
        service_number=service_number,
client=client,
idempotency_key=idempotency_key,

    )).parsed
