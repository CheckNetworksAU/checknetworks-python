from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_port_delegation_body import CreatePortDelegationBody
from ...models.create_port_delegation_response_201 import CreatePortDelegationResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    reference: str,
    *,
    body: CreatePortDelegationBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ports/{reference}/delegations".format(reference=quote(str(reference), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreatePortDelegationResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreatePortDelegationResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreatePortDelegationResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: CreatePortDelegationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreatePortDelegationResponse201 | Error]:
    """ Hand a Port's Step to a Person

     >**Required Scope(s):** voice:update

    Emails a named person a one-use link to do one step of this port, when
    you cannot do it yourself. `action` says which step.

    - `confirmPort`: the holder of the mobile number being ported enters the
      verification code texted to it, as `POST /ports/{reference}/confirm`
      does. It works only for a mobile port-in waiting for its code
      (`ppv_sent`).
    - `confirmAuthority`: the holder of the fixed-line number reads the
      Porting Authority and confirms it with their name and position. That
      becomes the port's Porting Authority and covers the Agent Authority. It
      works only for a port waiting for it (`awaiting_authority`), which you
      get by sending `authorityHolder` on `POST /ports`.

    Any other port is a `409`.

    The link opens a page on your end-user portal, in your branding. The
    person is emailed a code there first. They then see only the numbers being
    ported and the step, and they do it once. The link works for 7 days. When
    it is used you get `delegation.used`.

    The call answers `403` with the code `no_end_user_portal_access` when your
    account has no end-user portal. That is when it is turned off, or has no
    domain.

    The `Idempotency-Key` is required. A retry after a timeout answers with
    the first delegation and sends no second email.

    One link is open per step at a time. While one is open (`sent` and not
    expired), another for the same step is a `409`, to any address, and sends
    nothing. Resend it, or cancel it and hand the step over again.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (CreatePortDelegationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePortDelegationResponse201 | Error]
     """


    kwargs = _get_kwargs(
        reference=reference,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: CreatePortDelegationBody,
    idempotency_key: str | Unset = UNSET,

) -> CreatePortDelegationResponse201 | Error | None:
    """ Hand a Port's Step to a Person

     >**Required Scope(s):** voice:update

    Emails a named person a one-use link to do one step of this port, when
    you cannot do it yourself. `action` says which step.

    - `confirmPort`: the holder of the mobile number being ported enters the
      verification code texted to it, as `POST /ports/{reference}/confirm`
      does. It works only for a mobile port-in waiting for its code
      (`ppv_sent`).
    - `confirmAuthority`: the holder of the fixed-line number reads the
      Porting Authority and confirms it with their name and position. That
      becomes the port's Porting Authority and covers the Agent Authority. It
      works only for a port waiting for it (`awaiting_authority`), which you
      get by sending `authorityHolder` on `POST /ports`.

    Any other port is a `409`.

    The link opens a page on your end-user portal, in your branding. The
    person is emailed a code there first. They then see only the numbers being
    ported and the step, and they do it once. The link works for 7 days. When
    it is used you get `delegation.used`.

    The call answers `403` with the code `no_end_user_portal_access` when your
    account has no end-user portal. That is when it is turned off, or has no
    domain.

    The `Idempotency-Key` is required. A retry after a timeout answers with
    the first delegation and sends no second email.

    One link is open per step at a time. While one is open (`sent` and not
    expired), another for the same step is a `409`, to any address, and sends
    nothing. Resend it, or cancel it and hand the step over again.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (CreatePortDelegationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePortDelegationResponse201 | Error
     """


    return sync_detailed(
        reference=reference,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: CreatePortDelegationBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreatePortDelegationResponse201 | Error]:
    """ Hand a Port's Step to a Person

     >**Required Scope(s):** voice:update

    Emails a named person a one-use link to do one step of this port, when
    you cannot do it yourself. `action` says which step.

    - `confirmPort`: the holder of the mobile number being ported enters the
      verification code texted to it, as `POST /ports/{reference}/confirm`
      does. It works only for a mobile port-in waiting for its code
      (`ppv_sent`).
    - `confirmAuthority`: the holder of the fixed-line number reads the
      Porting Authority and confirms it with their name and position. That
      becomes the port's Porting Authority and covers the Agent Authority. It
      works only for a port waiting for it (`awaiting_authority`), which you
      get by sending `authorityHolder` on `POST /ports`.

    Any other port is a `409`.

    The link opens a page on your end-user portal, in your branding. The
    person is emailed a code there first. They then see only the numbers being
    ported and the step, and they do it once. The link works for 7 days. When
    it is used you get `delegation.used`.

    The call answers `403` with the code `no_end_user_portal_access` when your
    account has no end-user portal. That is when it is turned off, or has no
    domain.

    The `Idempotency-Key` is required. A retry after a timeout answers with
    the first delegation and sends no second email.

    One link is open per step at a time. While one is open (`sent` and not
    expired), another for the same step is a `409`, to any address, and sends
    nothing. Resend it, or cancel it and hand the step over again.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (CreatePortDelegationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePortDelegationResponse201 | Error]
     """


    kwargs = _get_kwargs(
        reference=reference,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    reference: str,
    *,
    client: AuthenticatedClient,
    body: CreatePortDelegationBody,
    idempotency_key: str | Unset = UNSET,

) -> CreatePortDelegationResponse201 | Error | None:
    """ Hand a Port's Step to a Person

     >**Required Scope(s):** voice:update

    Emails a named person a one-use link to do one step of this port, when
    you cannot do it yourself. `action` says which step.

    - `confirmPort`: the holder of the mobile number being ported enters the
      verification code texted to it, as `POST /ports/{reference}/confirm`
      does. It works only for a mobile port-in waiting for its code
      (`ppv_sent`).
    - `confirmAuthority`: the holder of the fixed-line number reads the
      Porting Authority and confirms it with their name and position. That
      becomes the port's Porting Authority and covers the Agent Authority. It
      works only for a port waiting for it (`awaiting_authority`), which you
      get by sending `authorityHolder` on `POST /ports`.

    Any other port is a `409`.

    The link opens a page on your end-user portal, in your branding. The
    person is emailed a code there first. They then see only the numbers being
    ported and the step, and they do it once. The link works for 7 days. When
    it is used you get `delegation.used`.

    The call answers `403` with the code `no_end_user_portal_access` when your
    account has no end-user portal. That is when it is turned off, or has no
    domain.

    The `Idempotency-Key` is required. A retry after a timeout answers with
    the first delegation and sends no second email.

    One link is open per step at a time. While one is open (`sent` and not
    expired), another for the same step is a `409`, to any address, and sends
    nothing. Resend it, or cancel it and hand the step over again.

    Args:
        reference (str):
        idempotency_key (str | Unset):
        body (CreatePortDelegationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePortDelegationResponse201 | Error
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
