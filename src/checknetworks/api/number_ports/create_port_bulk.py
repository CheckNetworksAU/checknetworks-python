from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_port_bulk_files_body import CreatePortBulkFilesBody
from ...models.create_port_bulk_response_201 import CreatePortBulkResponse201
from ...models.error import Error
from ...models.port_in_request import PortInRequest
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body:    PortInRequest  |     CreatePortBulkFilesBody  | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ports/bulk",
    }

    if isinstance(body, PortInRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreatePortBulkFilesBody):
        _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreatePortBulkResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreatePortBulkResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreatePortBulkResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body:    PortInRequest  |     CreatePortBulkFilesBody  | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreatePortBulkResponse201 | Error]:
    """ Request Several Mobile Port-Ins

     >**Required Scope(s):** voice:create

    Asks for up to 50 mobile numbers to be ported to you in one request, for
    example a business moving its staff's mobiles. It takes the fields of
    `POST /ports` for a `Mob` port, with every number in `numbers`.

    We make one port for each number. The end user, contact, `accountType`
    and its proof, the bill, `trunk`, `emergencyAddressId`, consents and
    `metadata` are shared. Each port is a standard mobile port of its own:

    - We text each number its own verification code. The person holding each
      phone confirms its own port: by replying to the text, or by you sending
      the code with `POST /ports/{reference}/confirm`. Send a fresh one with
      `POST /ports/{reference}/verification-code`.
    - Each port is lodged once its own code is confirmed. A port whose code
      is not confirmed waits; the others go ahead without it.
    - Each port has its own reference, state and events, as any port does.

    The ports share a `portGroup` reference. `GET /ports?portGroup=` lists
    them. The port contact gets one email listing them all, in place of one
    for each port.

    Every number is checked before any port is made. One the account may not
    port is a 422 on its own `numbers.N` and nothing is made: a number that
    is not a 10-digit mobile number, one listed twice, one already on another
    open port, or one whose verification failed in the last day. A number
    refused in the moment between the checks and its port being made (another
    port for it arriving) is listed in `refused`, and the others are made.

    `portType` must be `Mob`. There is no `externalRef`, since it names one
    port: set one on each port afterwards. `authorityHolder` is not taken: a
    mobile port is authorised by its code. An account that may not place
    orders gets a 403.

    Args:
        idempotency_key (str | Unset):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortBulkFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePortBulkResponse201 | Error]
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
    body:    PortInRequest  |     CreatePortBulkFilesBody  | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreatePortBulkResponse201 | Error | None:
    """ Request Several Mobile Port-Ins

     >**Required Scope(s):** voice:create

    Asks for up to 50 mobile numbers to be ported to you in one request, for
    example a business moving its staff's mobiles. It takes the fields of
    `POST /ports` for a `Mob` port, with every number in `numbers`.

    We make one port for each number. The end user, contact, `accountType`
    and its proof, the bill, `trunk`, `emergencyAddressId`, consents and
    `metadata` are shared. Each port is a standard mobile port of its own:

    - We text each number its own verification code. The person holding each
      phone confirms its own port: by replying to the text, or by you sending
      the code with `POST /ports/{reference}/confirm`. Send a fresh one with
      `POST /ports/{reference}/verification-code`.
    - Each port is lodged once its own code is confirmed. A port whose code
      is not confirmed waits; the others go ahead without it.
    - Each port has its own reference, state and events, as any port does.

    The ports share a `portGroup` reference. `GET /ports?portGroup=` lists
    them. The port contact gets one email listing them all, in place of one
    for each port.

    Every number is checked before any port is made. One the account may not
    port is a 422 on its own `numbers.N` and nothing is made: a number that
    is not a 10-digit mobile number, one listed twice, one already on another
    open port, or one whose verification failed in the last day. A number
    refused in the moment between the checks and its port being made (another
    port for it arriving) is listed in `refused`, and the others are made.

    `portType` must be `Mob`. There is no `externalRef`, since it names one
    port: set one on each port afterwards. `authorityHolder` is not taken: a
    mobile port is authorised by its code. An account that may not place
    orders gets a 403.

    Args:
        idempotency_key (str | Unset):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortBulkFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePortBulkResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body:    PortInRequest  |     CreatePortBulkFilesBody  | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreatePortBulkResponse201 | Error]:
    """ Request Several Mobile Port-Ins

     >**Required Scope(s):** voice:create

    Asks for up to 50 mobile numbers to be ported to you in one request, for
    example a business moving its staff's mobiles. It takes the fields of
    `POST /ports` for a `Mob` port, with every number in `numbers`.

    We make one port for each number. The end user, contact, `accountType`
    and its proof, the bill, `trunk`, `emergencyAddressId`, consents and
    `metadata` are shared. Each port is a standard mobile port of its own:

    - We text each number its own verification code. The person holding each
      phone confirms its own port: by replying to the text, or by you sending
      the code with `POST /ports/{reference}/confirm`. Send a fresh one with
      `POST /ports/{reference}/verification-code`.
    - Each port is lodged once its own code is confirmed. A port whose code
      is not confirmed waits; the others go ahead without it.
    - Each port has its own reference, state and events, as any port does.

    The ports share a `portGroup` reference. `GET /ports?portGroup=` lists
    them. The port contact gets one email listing them all, in place of one
    for each port.

    Every number is checked before any port is made. One the account may not
    port is a 422 on its own `numbers.N` and nothing is made: a number that
    is not a 10-digit mobile number, one listed twice, one already on another
    open port, or one whose verification failed in the last day. A number
    refused in the moment between the checks and its port being made (another
    port for it arriving) is listed in `refused`, and the others are made.

    `portType` must be `Mob`. There is no `externalRef`, since it names one
    port: set one on each port afterwards. `authorityHolder` is not taken: a
    mobile port is authorised by its code. An account that may not place
    orders gets a 403.

    Args:
        idempotency_key (str | Unset):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortBulkFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePortBulkResponse201 | Error]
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
    body:    PortInRequest  |     CreatePortBulkFilesBody  | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreatePortBulkResponse201 | Error | None:
    """ Request Several Mobile Port-Ins

     >**Required Scope(s):** voice:create

    Asks for up to 50 mobile numbers to be ported to you in one request, for
    example a business moving its staff's mobiles. It takes the fields of
    `POST /ports` for a `Mob` port, with every number in `numbers`.

    We make one port for each number. The end user, contact, `accountType`
    and its proof, the bill, `trunk`, `emergencyAddressId`, consents and
    `metadata` are shared. Each port is a standard mobile port of its own:

    - We text each number its own verification code. The person holding each
      phone confirms its own port: by replying to the text, or by you sending
      the code with `POST /ports/{reference}/confirm`. Send a fresh one with
      `POST /ports/{reference}/verification-code`.
    - Each port is lodged once its own code is confirmed. A port whose code
      is not confirmed waits; the others go ahead without it.
    - Each port has its own reference, state and events, as any port does.

    The ports share a `portGroup` reference. `GET /ports?portGroup=` lists
    them. The port contact gets one email listing them all, in place of one
    for each port.

    Every number is checked before any port is made. One the account may not
    port is a 422 on its own `numbers.N` and nothing is made: a number that
    is not a 10-digit mobile number, one listed twice, one already on another
    open port, or one whose verification failed in the last day. A number
    refused in the moment between the checks and its port being made (another
    port for it arriving) is listed in `refused`, and the others are made.

    `portType` must be `Mob`. There is no `externalRef`, since it names one
    port: set one on each port afterwards. `authorityHolder` is not taken: a
    mobile port is authorised by its code. An account that may not place
    orders gets a 403.

    Args:
        idempotency_key (str | Unset):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortBulkFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePortBulkResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
