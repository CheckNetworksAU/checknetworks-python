from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_port_files_body import CreatePortFilesBody
from ...models.create_port_response_201 import CreatePortResponse201
from ...models.error import Error
from ...models.port_in_request import PortInRequest
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body:    PortInRequest  |     CreatePortFilesBody  | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ports",
        "params": params,
    }

    if isinstance(body, PortInRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreatePortFilesBody):
        _kwargs["files"] = body.to_multipart()


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreatePortResponse201 | Error | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreatePortResponse201 | Error]:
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
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreatePortResponse201 | Error]:
    """ Request a Port-In

     >**Required Scope(s):** voice:create

    Asks for numbers to be ported to you from another carrier. It is the
    portal's port request form, with the same checks and the same refusals.

    - `portType` picks the kind of port. `CatA` is one fixed-line number.
      `CatC` is a list of fixed-line numbers. An entry ending `#` is a range
      of 10, and `##` is a range of 100. `Mob` is one mobile number.
      `Inbound` is one 13, 1300 or 1800 number. Every type but `CatC` takes
      one number. Send one request for each mobile number.
    - `trunk` and `emergencyAddressId` are where the numbers land when the
      port completes. `trunk` is a `sipUsername` from `GET /trunks`.
      `emergencyAddressId` comes from `GET /emergency-addresses`. Send
      `routeType` to forward the calls or send them to a SIP address instead,
      with `routeTarget`. Send `routeType: disconnected` and no `trunk` if you
      do not have a service yet. You can change all of it with `PATCH
      /ports/{reference}` until the cutover starts.
    - On a mobile port, `smsDelivery` is where its texts go. Calls and texts
      are routed separately.
    - Attach the most recent bill from the losing provider as a PDF of up to
      8 MB. Send the request as `multipart/form-data` to attach it. Every
      port needs the bill except a prepaid mobile one. For that, the holder's
      `dateOfBirth` is the proof instead.
    - Send `accountNumber`, the customer's account number with the losing
      provider. Every port needs it except a prepaid mobile one.
    - A mobile port needs `accountType`. Send `postpaid` with
      `accountNumber`, or `prepaid` with `dateOfBirth`.
    - A mobile port needs `handsetWillStopWorking: true`. It confirms the end
      user knows the number will stop working on the mobile phone it is in
      now. Calls and texts to it come to your service instead, with no SIM.
      Without it, the port is a 422 on `handsetWillStopWorking`. Any other
      port type must not send it.
    - You must accept `consents.portingAuthority` and `consents.terms`.
      `consents.authorisedAgent` is recommended. We record your API key as
      the one who gave the consents, under the name it had then. We do not
      record a user.
    - Send `consents.transferInformation: true` once you have given the end
      customer the information the TCP Code asks for before their number
      moves: the move is subject to validation, the service may be
      interrupted or change, the old provider may charge fees, how they are
      told it is complete and can check, and how to ask or complain. The port
      form shows wording to give them. Without it, the port is a 422.
    - Send `authorityOn`, the day the customer authorised the port. A mobile
      port is lodged within 60 days of it and any other within 90. If one
      waits longer, we don't lodge it: `port.actionRequired` is sent and
      `authorityRenewBy` is set on the port. Send the date of a new authority
      with `PATCH /ports/{reference}`, or we cancel the port after 14 days.
    - To have the number's holder give the Porting Authority instead, send
      `authorityHolder` with their `name` and `email`. Leave out
      `consents.portingAuthority`. This works for any port but `Mob`. We save
      the port in `awaiting_authority` and email the holder a link on your
      end-user portal. The link is `confirmAuthority` on
      `/ports/{reference}/delegations`. Their confirmation, with their name
      and position, becomes the port's Porting Authority and covers the Agent
      Authority. The port then moves to `requested` and we lodge it. We
      remind them after 7 days. We cancel the port after 14 days without a
      confirmation. An account with no end-user portal gets a `403` with
      `no_end_user_portal_access`.
    - `externalRef` and `metadata` are your own reference and key-value pairs
      for the port. Every port event carries them, and `GET /ports` filters by
      `externalRef`. `endUser` is the end user the port is for. Each number
      the port brings in is tagged to them, and takes the metadata, when it
      completes. A port that brings in one number also gives it the
      `externalRef`. Neither is the number's legal holder, whom `endUserName`
      names.

    A mobile port sends a verification code to the number straight away.
    Confirm it with `POST /ports/{reference}/confirm` within 30 minutes.
    `verificationCodeSent: false` means we could not send it yet. Send one
    with `POST /ports/{reference}/verification-code`.

    A number the account may not port is a 422 on `numbers.0`. That is a
    number that does not match the port type, a mobile number already on
    another open port, or one whose verification failed in the last day. An
    account that may not place orders gets a 403.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePortResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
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
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreatePortResponse201 | Error | None:
    """ Request a Port-In

     >**Required Scope(s):** voice:create

    Asks for numbers to be ported to you from another carrier. It is the
    portal's port request form, with the same checks and the same refusals.

    - `portType` picks the kind of port. `CatA` is one fixed-line number.
      `CatC` is a list of fixed-line numbers. An entry ending `#` is a range
      of 10, and `##` is a range of 100. `Mob` is one mobile number.
      `Inbound` is one 13, 1300 or 1800 number. Every type but `CatC` takes
      one number. Send one request for each mobile number.
    - `trunk` and `emergencyAddressId` are where the numbers land when the
      port completes. `trunk` is a `sipUsername` from `GET /trunks`.
      `emergencyAddressId` comes from `GET /emergency-addresses`. Send
      `routeType` to forward the calls or send them to a SIP address instead,
      with `routeTarget`. Send `routeType: disconnected` and no `trunk` if you
      do not have a service yet. You can change all of it with `PATCH
      /ports/{reference}` until the cutover starts.
    - On a mobile port, `smsDelivery` is where its texts go. Calls and texts
      are routed separately.
    - Attach the most recent bill from the losing provider as a PDF of up to
      8 MB. Send the request as `multipart/form-data` to attach it. Every
      port needs the bill except a prepaid mobile one. For that, the holder's
      `dateOfBirth` is the proof instead.
    - Send `accountNumber`, the customer's account number with the losing
      provider. Every port needs it except a prepaid mobile one.
    - A mobile port needs `accountType`. Send `postpaid` with
      `accountNumber`, or `prepaid` with `dateOfBirth`.
    - A mobile port needs `handsetWillStopWorking: true`. It confirms the end
      user knows the number will stop working on the mobile phone it is in
      now. Calls and texts to it come to your service instead, with no SIM.
      Without it, the port is a 422 on `handsetWillStopWorking`. Any other
      port type must not send it.
    - You must accept `consents.portingAuthority` and `consents.terms`.
      `consents.authorisedAgent` is recommended. We record your API key as
      the one who gave the consents, under the name it had then. We do not
      record a user.
    - Send `consents.transferInformation: true` once you have given the end
      customer the information the TCP Code asks for before their number
      moves: the move is subject to validation, the service may be
      interrupted or change, the old provider may charge fees, how they are
      told it is complete and can check, and how to ask or complain. The port
      form shows wording to give them. Without it, the port is a 422.
    - Send `authorityOn`, the day the customer authorised the port. A mobile
      port is lodged within 60 days of it and any other within 90. If one
      waits longer, we don't lodge it: `port.actionRequired` is sent and
      `authorityRenewBy` is set on the port. Send the date of a new authority
      with `PATCH /ports/{reference}`, or we cancel the port after 14 days.
    - To have the number's holder give the Porting Authority instead, send
      `authorityHolder` with their `name` and `email`. Leave out
      `consents.portingAuthority`. This works for any port but `Mob`. We save
      the port in `awaiting_authority` and email the holder a link on your
      end-user portal. The link is `confirmAuthority` on
      `/ports/{reference}/delegations`. Their confirmation, with their name
      and position, becomes the port's Porting Authority and covers the Agent
      Authority. The port then moves to `requested` and we lodge it. We
      remind them after 7 days. We cancel the port after 14 days without a
      confirmation. An account with no end-user portal gets a `403` with
      `no_end_user_portal_access`.
    - `externalRef` and `metadata` are your own reference and key-value pairs
      for the port. Every port event carries them, and `GET /ports` filters by
      `externalRef`. `endUser` is the end user the port is for. Each number
      the port brings in is tagged to them, and takes the metadata, when it
      completes. A port that brings in one number also gives it the
      `externalRef`. Neither is the number's legal holder, whom `endUserName`
      names.

    A mobile port sends a verification code to the number straight away.
    Confirm it with `POST /ports/{reference}/confirm` within 30 minutes.
    `verificationCodeSent: false` means we could not send it yet. Send one
    with `POST /ports/{reference}/verification-code`.

    A number the account may not port is a 422 on `numbers.0`. That is a
    number that does not match the port type, a mobile number already on
    another open port, or one whose verification failed in the last day. An
    account that may not place orders gets a 403.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePortResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body:    PortInRequest  |     CreatePortFilesBody  | Unset = UNSET,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreatePortResponse201 | Error]:
    """ Request a Port-In

     >**Required Scope(s):** voice:create

    Asks for numbers to be ported to you from another carrier. It is the
    portal's port request form, with the same checks and the same refusals.

    - `portType` picks the kind of port. `CatA` is one fixed-line number.
      `CatC` is a list of fixed-line numbers. An entry ending `#` is a range
      of 10, and `##` is a range of 100. `Mob` is one mobile number.
      `Inbound` is one 13, 1300 or 1800 number. Every type but `CatC` takes
      one number. Send one request for each mobile number.
    - `trunk` and `emergencyAddressId` are where the numbers land when the
      port completes. `trunk` is a `sipUsername` from `GET /trunks`.
      `emergencyAddressId` comes from `GET /emergency-addresses`. Send
      `routeType` to forward the calls or send them to a SIP address instead,
      with `routeTarget`. Send `routeType: disconnected` and no `trunk` if you
      do not have a service yet. You can change all of it with `PATCH
      /ports/{reference}` until the cutover starts.
    - On a mobile port, `smsDelivery` is where its texts go. Calls and texts
      are routed separately.
    - Attach the most recent bill from the losing provider as a PDF of up to
      8 MB. Send the request as `multipart/form-data` to attach it. Every
      port needs the bill except a prepaid mobile one. For that, the holder's
      `dateOfBirth` is the proof instead.
    - Send `accountNumber`, the customer's account number with the losing
      provider. Every port needs it except a prepaid mobile one.
    - A mobile port needs `accountType`. Send `postpaid` with
      `accountNumber`, or `prepaid` with `dateOfBirth`.
    - A mobile port needs `handsetWillStopWorking: true`. It confirms the end
      user knows the number will stop working on the mobile phone it is in
      now. Calls and texts to it come to your service instead, with no SIM.
      Without it, the port is a 422 on `handsetWillStopWorking`. Any other
      port type must not send it.
    - You must accept `consents.portingAuthority` and `consents.terms`.
      `consents.authorisedAgent` is recommended. We record your API key as
      the one who gave the consents, under the name it had then. We do not
      record a user.
    - Send `consents.transferInformation: true` once you have given the end
      customer the information the TCP Code asks for before their number
      moves: the move is subject to validation, the service may be
      interrupted or change, the old provider may charge fees, how they are
      told it is complete and can check, and how to ask or complain. The port
      form shows wording to give them. Without it, the port is a 422.
    - Send `authorityOn`, the day the customer authorised the port. A mobile
      port is lodged within 60 days of it and any other within 90. If one
      waits longer, we don't lodge it: `port.actionRequired` is sent and
      `authorityRenewBy` is set on the port. Send the date of a new authority
      with `PATCH /ports/{reference}`, or we cancel the port after 14 days.
    - To have the number's holder give the Porting Authority instead, send
      `authorityHolder` with their `name` and `email`. Leave out
      `consents.portingAuthority`. This works for any port but `Mob`. We save
      the port in `awaiting_authority` and email the holder a link on your
      end-user portal. The link is `confirmAuthority` on
      `/ports/{reference}/delegations`. Their confirmation, with their name
      and position, becomes the port's Porting Authority and covers the Agent
      Authority. The port then moves to `requested` and we lodge it. We
      remind them after 7 days. We cancel the port after 14 days without a
      confirmation. An account with no end-user portal gets a `403` with
      `no_end_user_portal_access`.
    - `externalRef` and `metadata` are your own reference and key-value pairs
      for the port. Every port event carries them, and `GET /ports` filters by
      `externalRef`. `endUser` is the end user the port is for. Each number
      the port brings in is tagged to them, and takes the metadata, when it
      completes. A port that brings in one number also gives it the
      `externalRef`. Neither is the number's legal holder, whom `endUserName`
      names.

    A mobile port sends a verification code to the number straight away.
    Confirm it with `POST /ports/{reference}/confirm` within 30 minutes.
    `verificationCodeSent: false` means we could not send it yet. Send one
    with `POST /ports/{reference}/verification-code`.

    A number the account may not port is a 422 on `numbers.0`. That is a
    number that does not match the port type, a mobile number already on
    another open port, or one whose verification failed in the last day. An
    account that may not place orders gets a 403.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePortResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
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
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreatePortResponse201 | Error | None:
    """ Request a Port-In

     >**Required Scope(s):** voice:create

    Asks for numbers to be ported to you from another carrier. It is the
    portal's port request form, with the same checks and the same refusals.

    - `portType` picks the kind of port. `CatA` is one fixed-line number.
      `CatC` is a list of fixed-line numbers. An entry ending `#` is a range
      of 10, and `##` is a range of 100. `Mob` is one mobile number.
      `Inbound` is one 13, 1300 or 1800 number. Every type but `CatC` takes
      one number. Send one request for each mobile number.
    - `trunk` and `emergencyAddressId` are where the numbers land when the
      port completes. `trunk` is a `sipUsername` from `GET /trunks`.
      `emergencyAddressId` comes from `GET /emergency-addresses`. Send
      `routeType` to forward the calls or send them to a SIP address instead,
      with `routeTarget`. Send `routeType: disconnected` and no `trunk` if you
      do not have a service yet. You can change all of it with `PATCH
      /ports/{reference}` until the cutover starts.
    - On a mobile port, `smsDelivery` is where its texts go. Calls and texts
      are routed separately.
    - Attach the most recent bill from the losing provider as a PDF of up to
      8 MB. Send the request as `multipart/form-data` to attach it. Every
      port needs the bill except a prepaid mobile one. For that, the holder's
      `dateOfBirth` is the proof instead.
    - Send `accountNumber`, the customer's account number with the losing
      provider. Every port needs it except a prepaid mobile one.
    - A mobile port needs `accountType`. Send `postpaid` with
      `accountNumber`, or `prepaid` with `dateOfBirth`.
    - A mobile port needs `handsetWillStopWorking: true`. It confirms the end
      user knows the number will stop working on the mobile phone it is in
      now. Calls and texts to it come to your service instead, with no SIM.
      Without it, the port is a 422 on `handsetWillStopWorking`. Any other
      port type must not send it.
    - You must accept `consents.portingAuthority` and `consents.terms`.
      `consents.authorisedAgent` is recommended. We record your API key as
      the one who gave the consents, under the name it had then. We do not
      record a user.
    - Send `consents.transferInformation: true` once you have given the end
      customer the information the TCP Code asks for before their number
      moves: the move is subject to validation, the service may be
      interrupted or change, the old provider may charge fees, how they are
      told it is complete and can check, and how to ask or complain. The port
      form shows wording to give them. Without it, the port is a 422.
    - Send `authorityOn`, the day the customer authorised the port. A mobile
      port is lodged within 60 days of it and any other within 90. If one
      waits longer, we don't lodge it: `port.actionRequired` is sent and
      `authorityRenewBy` is set on the port. Send the date of a new authority
      with `PATCH /ports/{reference}`, or we cancel the port after 14 days.
    - To have the number's holder give the Porting Authority instead, send
      `authorityHolder` with their `name` and `email`. Leave out
      `consents.portingAuthority`. This works for any port but `Mob`. We save
      the port in `awaiting_authority` and email the holder a link on your
      end-user portal. The link is `confirmAuthority` on
      `/ports/{reference}/delegations`. Their confirmation, with their name
      and position, becomes the port's Porting Authority and covers the Agent
      Authority. The port then moves to `requested` and we lodge it. We
      remind them after 7 days. We cancel the port after 14 days without a
      confirmation. An account with no end-user portal gets a `403` with
      `no_end_user_portal_access`.
    - `externalRef` and `metadata` are your own reference and key-value pairs
      for the port. Every port event carries them, and `GET /ports` filters by
      `externalRef`. `endUser` is the end user the port is for. Each number
      the port brings in is tagged to them, and takes the metadata, when it
      completes. A port that brings in one number also gives it the
      `externalRef`. Neither is the number's legal holder, whom `endUserName`
      names.

    A mobile port sends a verification code to the number straight away.
    Confirm it with `POST /ports/{reference}/confirm` within 30 minutes.
    `verificationCodeSent: false` means we could not send it yet. Send one
    with `POST /ports/{reference}/verification-code`.

    A number the account may not port is a 422 on `numbers.0`. That is a
    number that does not match the port type, a mobile number already on
    another open port, or one whose verification failed in the last day. An
    account that may not place orders gets a 403.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (PortInRequest): A port-in request, as the portal's port request form takes it.
        body (CreatePortFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePortResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
