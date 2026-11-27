from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_port_files_body import CreatePortFilesBody
from ...models.create_port_response_201 import CreatePortResponse201
from ...models.error import Error
from ...models.port_in_request import PortInRequest
from typing import cast



def _get_kwargs(
    *,
    body:    PortInRequest  |     CreatePortFilesBody  | Unset = UNSET,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ports",
    }

    if isinstance(body, PortInRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreatePortFilesBody):
        _kwargs["files"] = body.to_multipart()

        headers["Content-Type"] = "multipart/form-data; boundary=+++"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CreatePortResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreatePortResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CreatePortResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body:    PortInRequest  |     CreatePortFilesBody  | Unset = UNSET,
    idempotency_key: str,

) -> Response[CreatePortResponse201 | Error]:
    """ Request a Port-In

     >**Required Scope(s):** voice:create

    Ask for numbers to be ported to you from another carrier, as the portal's
    port request form does, with the same checks and the same refusals.

    - `portType` picks the kind of port: `CatA` (one fixed-line number),
      `CatC` (a list of fixed-line numbers; an entry ending `#` is a range of
      10, `##` a range of 100), `Mob` (one mobile number) or `Inbound` (one
      13, 1300 or 1800 number). Every type but `CatC` takes one number.
    - `trunk` (a `sipUsername` from `GET /trunks`) and `emergencyAddressId`
      (from `GET /emergency-addresses`) are where the numbers land when the
      port completes.
    - The most recent bill from the losing provider, as a PDF of up to 8 MB,
      is required on every port except a prepaid mobile one, whose holder's
      `dateOfBirth` is the proof instead. Send the request as
      `multipart/form-data` to attach it.
    - A mobile port needs `accountType`: `postpaid` with the losing carrier's
      `accountNumber`, or `prepaid` with `dateOfBirth`.
    - `consents.portingAuthority` and `consents.terms` must be accepted;
      `consents.authorisedAgent` is recommended. Your API key is recorded as
      the one who gave them (its name, as it was then), not a user.
    - To have the number's holder give the Porting Authority instead, send
      `authorityHolder` with their `name` and `email` and leave out
      `consents.portingAuthority` (any port but `Mob`). The port is saved in
      `awaiting_authority` and the holder is emailed a link
      (`confirmAuthority`, on `/ports/{reference}/delegations`) on your
      end-user portal. Their confirmation, with their name and position, is
      the port's Porting Authority and covers the Agent Authority; the port
      then moves to `requested` and we lodge it. They are reminded after 7
      days, and the port is cancelled after 14 without it. An account with
      no end-user portal is a `403` with `no_end_user_portal_access`.

    A mobile port sends a verification code to the number straight away:
    confirm it with `POST /ports/{reference}/confirm` within 30 minutes.
    `verificationCodeSent: false` means it could not be sent yet; send one
    with `POST /ports/{reference}/verification-code`.

    A number the account may not port is a 422 on `numbers.0`: one that does
    not match the port type, or a mobile number already on another open
    port, or whose verification failed in the last day. An account that may
    not place orders is a 403.

    Args:
        idempotency_key (str):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePortResponse201 | Error]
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
    body:    PortInRequest  |     CreatePortFilesBody  | Unset = UNSET,
    idempotency_key: str,

) -> CreatePortResponse201 | Error | None:
    """ Request a Port-In

     >**Required Scope(s):** voice:create

    Ask for numbers to be ported to you from another carrier, as the portal's
    port request form does, with the same checks and the same refusals.

    - `portType` picks the kind of port: `CatA` (one fixed-line number),
      `CatC` (a list of fixed-line numbers; an entry ending `#` is a range of
      10, `##` a range of 100), `Mob` (one mobile number) or `Inbound` (one
      13, 1300 or 1800 number). Every type but `CatC` takes one number.
    - `trunk` (a `sipUsername` from `GET /trunks`) and `emergencyAddressId`
      (from `GET /emergency-addresses`) are where the numbers land when the
      port completes.
    - The most recent bill from the losing provider, as a PDF of up to 8 MB,
      is required on every port except a prepaid mobile one, whose holder's
      `dateOfBirth` is the proof instead. Send the request as
      `multipart/form-data` to attach it.
    - A mobile port needs `accountType`: `postpaid` with the losing carrier's
      `accountNumber`, or `prepaid` with `dateOfBirth`.
    - `consents.portingAuthority` and `consents.terms` must be accepted;
      `consents.authorisedAgent` is recommended. Your API key is recorded as
      the one who gave them (its name, as it was then), not a user.
    - To have the number's holder give the Porting Authority instead, send
      `authorityHolder` with their `name` and `email` and leave out
      `consents.portingAuthority` (any port but `Mob`). The port is saved in
      `awaiting_authority` and the holder is emailed a link
      (`confirmAuthority`, on `/ports/{reference}/delegations`) on your
      end-user portal. Their confirmation, with their name and position, is
      the port's Porting Authority and covers the Agent Authority; the port
      then moves to `requested` and we lodge it. They are reminded after 7
      days, and the port is cancelled after 14 without it. An account with
      no end-user portal is a `403` with `no_end_user_portal_access`.

    A mobile port sends a verification code to the number straight away:
    confirm it with `POST /ports/{reference}/confirm` within 30 minutes.
    `verificationCodeSent: false` means it could not be sent yet; send one
    with `POST /ports/{reference}/verification-code`.

    A number the account may not port is a 422 on `numbers.0`: one that does
    not match the port type, or a mobile number already on another open
    port, or whose verification failed in the last day. An account that may
    not place orders is a 403.

    Args:
        idempotency_key (str):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePortResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body:    PortInRequest  |     CreatePortFilesBody  | Unset = UNSET,
    idempotency_key: str,

) -> Response[CreatePortResponse201 | Error]:
    """ Request a Port-In

     >**Required Scope(s):** voice:create

    Ask for numbers to be ported to you from another carrier, as the portal's
    port request form does, with the same checks and the same refusals.

    - `portType` picks the kind of port: `CatA` (one fixed-line number),
      `CatC` (a list of fixed-line numbers; an entry ending `#` is a range of
      10, `##` a range of 100), `Mob` (one mobile number) or `Inbound` (one
      13, 1300 or 1800 number). Every type but `CatC` takes one number.
    - `trunk` (a `sipUsername` from `GET /trunks`) and `emergencyAddressId`
      (from `GET /emergency-addresses`) are where the numbers land when the
      port completes.
    - The most recent bill from the losing provider, as a PDF of up to 8 MB,
      is required on every port except a prepaid mobile one, whose holder's
      `dateOfBirth` is the proof instead. Send the request as
      `multipart/form-data` to attach it.
    - A mobile port needs `accountType`: `postpaid` with the losing carrier's
      `accountNumber`, or `prepaid` with `dateOfBirth`.
    - `consents.portingAuthority` and `consents.terms` must be accepted;
      `consents.authorisedAgent` is recommended. Your API key is recorded as
      the one who gave them (its name, as it was then), not a user.
    - To have the number's holder give the Porting Authority instead, send
      `authorityHolder` with their `name` and `email` and leave out
      `consents.portingAuthority` (any port but `Mob`). The port is saved in
      `awaiting_authority` and the holder is emailed a link
      (`confirmAuthority`, on `/ports/{reference}/delegations`) on your
      end-user portal. Their confirmation, with their name and position, is
      the port's Porting Authority and covers the Agent Authority; the port
      then moves to `requested` and we lodge it. They are reminded after 7
      days, and the port is cancelled after 14 without it. An account with
      no end-user portal is a `403` with `no_end_user_portal_access`.

    A mobile port sends a verification code to the number straight away:
    confirm it with `POST /ports/{reference}/confirm` within 30 minutes.
    `verificationCodeSent: false` means it could not be sent yet; send one
    with `POST /ports/{reference}/verification-code`.

    A number the account may not port is a 422 on `numbers.0`: one that does
    not match the port type, or a mobile number already on another open
    port, or whose verification failed in the last day. An account that may
    not place orders is a 403.

    Args:
        idempotency_key (str):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePortResponse201 | Error]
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
    body:    PortInRequest  |     CreatePortFilesBody  | Unset = UNSET,
    idempotency_key: str,

) -> CreatePortResponse201 | Error | None:
    """ Request a Port-In

     >**Required Scope(s):** voice:create

    Ask for numbers to be ported to you from another carrier, as the portal's
    port request form does, with the same checks and the same refusals.

    - `portType` picks the kind of port: `CatA` (one fixed-line number),
      `CatC` (a list of fixed-line numbers; an entry ending `#` is a range of
      10, `##` a range of 100), `Mob` (one mobile number) or `Inbound` (one
      13, 1300 or 1800 number). Every type but `CatC` takes one number.
    - `trunk` (a `sipUsername` from `GET /trunks`) and `emergencyAddressId`
      (from `GET /emergency-addresses`) are where the numbers land when the
      port completes.
    - The most recent bill from the losing provider, as a PDF of up to 8 MB,
      is required on every port except a prepaid mobile one, whose holder's
      `dateOfBirth` is the proof instead. Send the request as
      `multipart/form-data` to attach it.
    - A mobile port needs `accountType`: `postpaid` with the losing carrier's
      `accountNumber`, or `prepaid` with `dateOfBirth`.
    - `consents.portingAuthority` and `consents.terms` must be accepted;
      `consents.authorisedAgent` is recommended. Your API key is recorded as
      the one who gave them (its name, as it was then), not a user.
    - To have the number's holder give the Porting Authority instead, send
      `authorityHolder` with their `name` and `email` and leave out
      `consents.portingAuthority` (any port but `Mob`). The port is saved in
      `awaiting_authority` and the holder is emailed a link
      (`confirmAuthority`, on `/ports/{reference}/delegations`) on your
      end-user portal. Their confirmation, with their name and position, is
      the port's Porting Authority and covers the Agent Authority; the port
      then moves to `requested` and we lodge it. They are reminded after 7
      days, and the port is cancelled after 14 without it. An account with
      no end-user portal is a `403` with `no_end_user_portal_access`.

    A mobile port sends a verification code to the number straight away:
    confirm it with `POST /ports/{reference}/confirm` within 30 minutes.
    `verificationCodeSent: false` means it could not be sent yet; send one
    with `POST /ports/{reference}/verification-code`.

    A number the account may not port is a 422 on `numbers.0`: one that does
    not match the port type, or a mobile number already on another open
    port, or whose verification failed in the last day. An account that may
    not place orders is a 403.

    Args:
        idempotency_key (str):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePortResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
