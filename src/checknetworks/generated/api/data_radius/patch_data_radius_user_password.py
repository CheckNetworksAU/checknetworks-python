from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_data_radius_user_password_body import PatchDataRadiusUserPasswordBody
from ...models.patch_data_radius_user_password_response_200 import PatchDataRadiusUserPasswordResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    body: PatchDataRadiusUserPasswordBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/data/radius/{ref}/password".format(ref=quote(str(ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PatchDataRadiusUserPasswordResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchDataRadiusUserPasswordResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PatchDataRadiusUserPasswordResponse200]:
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
    body: PatchDataRadiusUserPasswordBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchDataRadiusUserPasswordResponse200]:
    """ Change a User's Password

     Set a new password for this user.

    A change is accepted only where it takes effect: a live PPPoE service
    that logs on to Check Networks' own RADIUS, while PPPoE is offered.
    Anything else is `422` and nothing is changed:

    - PPPoE is not offered yet (every service logs on over IPoE today);
    - the service is not live (suspended or cancelled);
    - the service logs on at the carrier, which holds its password;
    - the service does not log on with a password at all (IPoE).

    A reference that is not one of your services is `404`, whatever the
    body holds.

    The password is 8 to 64 printable ASCII characters (letters, digits,
    spaces and symbols), with no `'` or `\\`; the same rule as a password
    chosen at provisioning.

    The service keeps its current session and re-authenticates with the new
    password the next time it connects, so the CPE has to be reconfigured to
    match. Changes are recorded against the service in the same way as reads.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PatchDataRadiusUserPasswordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchDataRadiusUserPasswordResponse200]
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
    body: PatchDataRadiusUserPasswordBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchDataRadiusUserPasswordResponse200 | None:
    """ Change a User's Password

     Set a new password for this user.

    A change is accepted only where it takes effect: a live PPPoE service
    that logs on to Check Networks' own RADIUS, while PPPoE is offered.
    Anything else is `422` and nothing is changed:

    - PPPoE is not offered yet (every service logs on over IPoE today);
    - the service is not live (suspended or cancelled);
    - the service logs on at the carrier, which holds its password;
    - the service does not log on with a password at all (IPoE).

    A reference that is not one of your services is `404`, whatever the
    body holds.

    The password is 8 to 64 printable ASCII characters (letters, digits,
    spaces and symbols), with no `'` or `\\`; the same rule as a password
    chosen at provisioning.

    The service keeps its current session and re-authenticates with the new
    password the next time it connects, so the CPE has to be reconfigured to
    match. Changes are recorded against the service in the same way as reads.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PatchDataRadiusUserPasswordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchDataRadiusUserPasswordResponse200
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
    body: PatchDataRadiusUserPasswordBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchDataRadiusUserPasswordResponse200]:
    """ Change a User's Password

     Set a new password for this user.

    A change is accepted only where it takes effect: a live PPPoE service
    that logs on to Check Networks' own RADIUS, while PPPoE is offered.
    Anything else is `422` and nothing is changed:

    - PPPoE is not offered yet (every service logs on over IPoE today);
    - the service is not live (suspended or cancelled);
    - the service logs on at the carrier, which holds its password;
    - the service does not log on with a password at all (IPoE).

    A reference that is not one of your services is `404`, whatever the
    body holds.

    The password is 8 to 64 printable ASCII characters (letters, digits,
    spaces and symbols), with no `'` or `\\`; the same rule as a password
    chosen at provisioning.

    The service keeps its current session and re-authenticates with the new
    password the next time it connects, so the CPE has to be reconfigured to
    match. Changes are recorded against the service in the same way as reads.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PatchDataRadiusUserPasswordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchDataRadiusUserPasswordResponse200]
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
    body: PatchDataRadiusUserPasswordBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchDataRadiusUserPasswordResponse200 | None:
    """ Change a User's Password

     Set a new password for this user.

    A change is accepted only where it takes effect: a live PPPoE service
    that logs on to Check Networks' own RADIUS, while PPPoE is offered.
    Anything else is `422` and nothing is changed:

    - PPPoE is not offered yet (every service logs on over IPoE today);
    - the service is not live (suspended or cancelled);
    - the service logs on at the carrier, which holds its password;
    - the service does not log on with a password at all (IPoE).

    A reference that is not one of your services is `404`, whatever the
    body holds.

    The password is 8 to 64 printable ASCII characters (letters, digits,
    spaces and symbols), with no `'` or `\\`; the same rule as a password
    chosen at provisioning.

    The service keeps its current session and re-authenticates with the new
    password the next time it connects, so the CPE has to be reconfigured to
    match. Changes are recorded against the service in the same way as reads.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PatchDataRadiusUserPasswordBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchDataRadiusUserPasswordResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
