from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_number_body import UpdateNumberBody
from ...models.update_number_response_200 import UpdateNumberResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    number: str,
    *,
    body: UpdateNumberBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/numbers/{number}".format(number=quote(str(number), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateNumberResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateNumberResponse200.from_dict(response.json())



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

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())



        return response_410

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateNumberResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    number: str,
    *,
    client: AuthenticatedClient,
    body: UpdateNumberBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateNumberResponse200]:
    """ Update Phone Number

     >**Required Scope(s):** voice:update

    Updates the label, inbound routing or emergency address of a DID phone number on your account.

    Send any combination of the fields below. Fields you leave out are unchanged. A request with only
    `description` leaves the routing as it is. We check every field before we apply any, so a `422`
    means
    nothing changed.

    **One route.** `routeType` and `routeTarget` set a single route. What `routeTarget` holds depends on
    `routeType`:

    - `trunk`: the target trunk's `sipUsername`, as `GET /trunks` returns it, or a Teams Direct Routing
      service's `label`, as `GET /teams-direct-routing` returns it.
    - `redirect`: the destination phone number.
    - `sip_address`: a SIP URI such as `sip:user@host`. Private and reserved hosts are rejected.
    - `ai_agent`: the SIP address of your AI agent, such as `sip:agent@sip.example.com`, with a port if
    it
      has one and nothing after a `;`. Private and reserved hosts are rejected. `sipAgent` holds its
      security and its login. TLS and SRTP are on unless you send them as false. `sipAgent.password` is
      write-only: leave it out to keep the one the number has for that host.
    - `application`: the `id` of one of your Voice API applications, as `GET /voice/applications`
    returns it.
      A call it may not have, such as one over its `maxCalls`, goes to the number's next route. So does
    one
      it has not taken within 10 seconds, by answering `voice.call.initiated` with a `2xx` or sending a
    command.
    - `fax2email`: the destination email address. Only a number on one of your fax plans (`faxEnabled`)
      can be routed here. Any other number answers `422` on `routeType`.
    - `voicemail`: no target. The call is answered and recorded to a mailbox on your account, and each
      message is emailed to the addresses in `voicemailBox.emails`, one to five. `voicemailBox.pin` sets
      the mailbox PIN; without one we set a PIN nobody knows. A number already routed to voicemail keeps
      its mailbox: leave `emails` or `pin` out to keep them. Nothing can follow a voicemail route.
    - `disconnected`: no target. `disconnectResponse` says what the caller hears. It is `hangup` when
      you leave it out.

    A single route replaces the number's whole chain. A number can have more than one route
    (`hasAdvancedRouting`). That means a failover, time-of-day or geographic routing. For such a number,
    `routeType` answers `409` and changes nothing, unless you also send `replaceRouting: true`.

    **The whole chain.** `routing` sets every route at once. It holds a first route, up to three
    failovers,
    time-of-day windows and geographic rules. We check each step by the same rules as the portal. Read
    `routing` from `GET`, change it and send it back. You cannot send `routing` with `routeType`.

    **Emergency address.** On a spare number the new address applies at once. On a number in use, we
    send it
    to the IPND record shortly after the call. The response shows `emergencyAddressChange` with
    `status: pending`. `emergencyAddressId` keeps the old address until the change is done. After that,
    `GET /numbers/{number}` shows the new one.

    **SMS delivery.** `smsDelivery` sets where a mobile number's inbound SMS are delivered. Any other
    number
    answers `422`. The portal's rules apply:

    - A field you leave out of `smsDelivery` keeps what is stored. `method: null` turns forwarding off.
      Messages are still received and stored.
    - `webhook` needs a public HTTPS `destination`. A private or reserved address is refused. `email`
    needs
      a valid email address. `teams` needs none: it sends each SMS to the number's Microsoft Teams links
      (`/numbers/{number}/teams-links`), and `teamsMode` says whether it takes one Teams user or many.
    - `teams` needs your confirmation, `teamsConfirmed: true`, that the text of messages to and from the
      number passes through Microsoft's Bot Framework service to reach Microsoft Teams, and that
    Microsoft may
      process it outside Australia. A request that turns Teams on, or that leaves a number on Teams with
    no
      confirmation on record, answers `422` on `smsDelivery.teamsConfirmed` without it, and nothing
    changes.
      A number already confirmed is not asked again. We record the confirmation with the key that gave
    it
      and when. Turning Teams off withdraws it.
    - We sign every webhook request. See the `SmsDelivery` schema.
    - For `yeastar`, send the `secret` set on the PBX. It is required while none is stored.
    - For `generic` and `3cx`, leave `secret` out. We generate one and return it once, as
      `smsDelivery.secret` in this answer. A retry with the same `Idempotency-Key` returns
      it again for 24 hours only, then answers `410`.
    - A blank `secret` keeps the stored one. Switching to `email`, `teams` or off removes it.
    - `secret` is write-only. A read never returns it.

    **A Res Line always has a number.** A route that takes away the last number ringing a Res Line
    answers
    `409` `res_line_needs_number` and changes nothing. `error.resLines` names each line. Send the
    request
    again with `resLineResolutions`, which holds a choice for each line. You can give the line a new
    number,
    move another of your numbers to it, suspend it or cancel it. We make the route and the choices
    together.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (UpdateNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateNumberResponse200]
     """


    kwargs = _get_kwargs(
        number=number,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    number: str,
    *,
    client: AuthenticatedClient,
    body: UpdateNumberBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateNumberResponse200 | None:
    """ Update Phone Number

     >**Required Scope(s):** voice:update

    Updates the label, inbound routing or emergency address of a DID phone number on your account.

    Send any combination of the fields below. Fields you leave out are unchanged. A request with only
    `description` leaves the routing as it is. We check every field before we apply any, so a `422`
    means
    nothing changed.

    **One route.** `routeType` and `routeTarget` set a single route. What `routeTarget` holds depends on
    `routeType`:

    - `trunk`: the target trunk's `sipUsername`, as `GET /trunks` returns it, or a Teams Direct Routing
      service's `label`, as `GET /teams-direct-routing` returns it.
    - `redirect`: the destination phone number.
    - `sip_address`: a SIP URI such as `sip:user@host`. Private and reserved hosts are rejected.
    - `ai_agent`: the SIP address of your AI agent, such as `sip:agent@sip.example.com`, with a port if
    it
      has one and nothing after a `;`. Private and reserved hosts are rejected. `sipAgent` holds its
      security and its login. TLS and SRTP are on unless you send them as false. `sipAgent.password` is
      write-only: leave it out to keep the one the number has for that host.
    - `application`: the `id` of one of your Voice API applications, as `GET /voice/applications`
    returns it.
      A call it may not have, such as one over its `maxCalls`, goes to the number's next route. So does
    one
      it has not taken within 10 seconds, by answering `voice.call.initiated` with a `2xx` or sending a
    command.
    - `fax2email`: the destination email address. Only a number on one of your fax plans (`faxEnabled`)
      can be routed here. Any other number answers `422` on `routeType`.
    - `voicemail`: no target. The call is answered and recorded to a mailbox on your account, and each
      message is emailed to the addresses in `voicemailBox.emails`, one to five. `voicemailBox.pin` sets
      the mailbox PIN; without one we set a PIN nobody knows. A number already routed to voicemail keeps
      its mailbox: leave `emails` or `pin` out to keep them. Nothing can follow a voicemail route.
    - `disconnected`: no target. `disconnectResponse` says what the caller hears. It is `hangup` when
      you leave it out.

    A single route replaces the number's whole chain. A number can have more than one route
    (`hasAdvancedRouting`). That means a failover, time-of-day or geographic routing. For such a number,
    `routeType` answers `409` and changes nothing, unless you also send `replaceRouting: true`.

    **The whole chain.** `routing` sets every route at once. It holds a first route, up to three
    failovers,
    time-of-day windows and geographic rules. We check each step by the same rules as the portal. Read
    `routing` from `GET`, change it and send it back. You cannot send `routing` with `routeType`.

    **Emergency address.** On a spare number the new address applies at once. On a number in use, we
    send it
    to the IPND record shortly after the call. The response shows `emergencyAddressChange` with
    `status: pending`. `emergencyAddressId` keeps the old address until the change is done. After that,
    `GET /numbers/{number}` shows the new one.

    **SMS delivery.** `smsDelivery` sets where a mobile number's inbound SMS are delivered. Any other
    number
    answers `422`. The portal's rules apply:

    - A field you leave out of `smsDelivery` keeps what is stored. `method: null` turns forwarding off.
      Messages are still received and stored.
    - `webhook` needs a public HTTPS `destination`. A private or reserved address is refused. `email`
    needs
      a valid email address. `teams` needs none: it sends each SMS to the number's Microsoft Teams links
      (`/numbers/{number}/teams-links`), and `teamsMode` says whether it takes one Teams user or many.
    - `teams` needs your confirmation, `teamsConfirmed: true`, that the text of messages to and from the
      number passes through Microsoft's Bot Framework service to reach Microsoft Teams, and that
    Microsoft may
      process it outside Australia. A request that turns Teams on, or that leaves a number on Teams with
    no
      confirmation on record, answers `422` on `smsDelivery.teamsConfirmed` without it, and nothing
    changes.
      A number already confirmed is not asked again. We record the confirmation with the key that gave
    it
      and when. Turning Teams off withdraws it.
    - We sign every webhook request. See the `SmsDelivery` schema.
    - For `yeastar`, send the `secret` set on the PBX. It is required while none is stored.
    - For `generic` and `3cx`, leave `secret` out. We generate one and return it once, as
      `smsDelivery.secret` in this answer. A retry with the same `Idempotency-Key` returns
      it again for 24 hours only, then answers `410`.
    - A blank `secret` keeps the stored one. Switching to `email`, `teams` or off removes it.
    - `secret` is write-only. A read never returns it.

    **A Res Line always has a number.** A route that takes away the last number ringing a Res Line
    answers
    `409` `res_line_needs_number` and changes nothing. `error.resLines` names each line. Send the
    request
    again with `resLineResolutions`, which holds a choice for each line. You can give the line a new
    number,
    move another of your numbers to it, suspend it or cancel it. We make the route and the choices
    together.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (UpdateNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateNumberResponse200
     """


    return sync_detailed(
        number=number,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    number: str,
    *,
    client: AuthenticatedClient,
    body: UpdateNumberBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateNumberResponse200]:
    """ Update Phone Number

     >**Required Scope(s):** voice:update

    Updates the label, inbound routing or emergency address of a DID phone number on your account.

    Send any combination of the fields below. Fields you leave out are unchanged. A request with only
    `description` leaves the routing as it is. We check every field before we apply any, so a `422`
    means
    nothing changed.

    **One route.** `routeType` and `routeTarget` set a single route. What `routeTarget` holds depends on
    `routeType`:

    - `trunk`: the target trunk's `sipUsername`, as `GET /trunks` returns it, or a Teams Direct Routing
      service's `label`, as `GET /teams-direct-routing` returns it.
    - `redirect`: the destination phone number.
    - `sip_address`: a SIP URI such as `sip:user@host`. Private and reserved hosts are rejected.
    - `ai_agent`: the SIP address of your AI agent, such as `sip:agent@sip.example.com`, with a port if
    it
      has one and nothing after a `;`. Private and reserved hosts are rejected. `sipAgent` holds its
      security and its login. TLS and SRTP are on unless you send them as false. `sipAgent.password` is
      write-only: leave it out to keep the one the number has for that host.
    - `application`: the `id` of one of your Voice API applications, as `GET /voice/applications`
    returns it.
      A call it may not have, such as one over its `maxCalls`, goes to the number's next route. So does
    one
      it has not taken within 10 seconds, by answering `voice.call.initiated` with a `2xx` or sending a
    command.
    - `fax2email`: the destination email address. Only a number on one of your fax plans (`faxEnabled`)
      can be routed here. Any other number answers `422` on `routeType`.
    - `voicemail`: no target. The call is answered and recorded to a mailbox on your account, and each
      message is emailed to the addresses in `voicemailBox.emails`, one to five. `voicemailBox.pin` sets
      the mailbox PIN; without one we set a PIN nobody knows. A number already routed to voicemail keeps
      its mailbox: leave `emails` or `pin` out to keep them. Nothing can follow a voicemail route.
    - `disconnected`: no target. `disconnectResponse` says what the caller hears. It is `hangup` when
      you leave it out.

    A single route replaces the number's whole chain. A number can have more than one route
    (`hasAdvancedRouting`). That means a failover, time-of-day or geographic routing. For such a number,
    `routeType` answers `409` and changes nothing, unless you also send `replaceRouting: true`.

    **The whole chain.** `routing` sets every route at once. It holds a first route, up to three
    failovers,
    time-of-day windows and geographic rules. We check each step by the same rules as the portal. Read
    `routing` from `GET`, change it and send it back. You cannot send `routing` with `routeType`.

    **Emergency address.** On a spare number the new address applies at once. On a number in use, we
    send it
    to the IPND record shortly after the call. The response shows `emergencyAddressChange` with
    `status: pending`. `emergencyAddressId` keeps the old address until the change is done. After that,
    `GET /numbers/{number}` shows the new one.

    **SMS delivery.** `smsDelivery` sets where a mobile number's inbound SMS are delivered. Any other
    number
    answers `422`. The portal's rules apply:

    - A field you leave out of `smsDelivery` keeps what is stored. `method: null` turns forwarding off.
      Messages are still received and stored.
    - `webhook` needs a public HTTPS `destination`. A private or reserved address is refused. `email`
    needs
      a valid email address. `teams` needs none: it sends each SMS to the number's Microsoft Teams links
      (`/numbers/{number}/teams-links`), and `teamsMode` says whether it takes one Teams user or many.
    - `teams` needs your confirmation, `teamsConfirmed: true`, that the text of messages to and from the
      number passes through Microsoft's Bot Framework service to reach Microsoft Teams, and that
    Microsoft may
      process it outside Australia. A request that turns Teams on, or that leaves a number on Teams with
    no
      confirmation on record, answers `422` on `smsDelivery.teamsConfirmed` without it, and nothing
    changes.
      A number already confirmed is not asked again. We record the confirmation with the key that gave
    it
      and when. Turning Teams off withdraws it.
    - We sign every webhook request. See the `SmsDelivery` schema.
    - For `yeastar`, send the `secret` set on the PBX. It is required while none is stored.
    - For `generic` and `3cx`, leave `secret` out. We generate one and return it once, as
      `smsDelivery.secret` in this answer. A retry with the same `Idempotency-Key` returns
      it again for 24 hours only, then answers `410`.
    - A blank `secret` keeps the stored one. Switching to `email`, `teams` or off removes it.
    - `secret` is write-only. A read never returns it.

    **A Res Line always has a number.** A route that takes away the last number ringing a Res Line
    answers
    `409` `res_line_needs_number` and changes nothing. `error.resLines` names each line. Send the
    request
    again with `resLineResolutions`, which holds a choice for each line. You can give the line a new
    number,
    move another of your numbers to it, suspend it or cancel it. We make the route and the choices
    together.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (UpdateNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateNumberResponse200]
     """


    kwargs = _get_kwargs(
        number=number,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    number: str,
    *,
    client: AuthenticatedClient,
    body: UpdateNumberBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateNumberResponse200 | None:
    """ Update Phone Number

     >**Required Scope(s):** voice:update

    Updates the label, inbound routing or emergency address of a DID phone number on your account.

    Send any combination of the fields below. Fields you leave out are unchanged. A request with only
    `description` leaves the routing as it is. We check every field before we apply any, so a `422`
    means
    nothing changed.

    **One route.** `routeType` and `routeTarget` set a single route. What `routeTarget` holds depends on
    `routeType`:

    - `trunk`: the target trunk's `sipUsername`, as `GET /trunks` returns it, or a Teams Direct Routing
      service's `label`, as `GET /teams-direct-routing` returns it.
    - `redirect`: the destination phone number.
    - `sip_address`: a SIP URI such as `sip:user@host`. Private and reserved hosts are rejected.
    - `ai_agent`: the SIP address of your AI agent, such as `sip:agent@sip.example.com`, with a port if
    it
      has one and nothing after a `;`. Private and reserved hosts are rejected. `sipAgent` holds its
      security and its login. TLS and SRTP are on unless you send them as false. `sipAgent.password` is
      write-only: leave it out to keep the one the number has for that host.
    - `application`: the `id` of one of your Voice API applications, as `GET /voice/applications`
    returns it.
      A call it may not have, such as one over its `maxCalls`, goes to the number's next route. So does
    one
      it has not taken within 10 seconds, by answering `voice.call.initiated` with a `2xx` or sending a
    command.
    - `fax2email`: the destination email address. Only a number on one of your fax plans (`faxEnabled`)
      can be routed here. Any other number answers `422` on `routeType`.
    - `voicemail`: no target. The call is answered and recorded to a mailbox on your account, and each
      message is emailed to the addresses in `voicemailBox.emails`, one to five. `voicemailBox.pin` sets
      the mailbox PIN; without one we set a PIN nobody knows. A number already routed to voicemail keeps
      its mailbox: leave `emails` or `pin` out to keep them. Nothing can follow a voicemail route.
    - `disconnected`: no target. `disconnectResponse` says what the caller hears. It is `hangup` when
      you leave it out.

    A single route replaces the number's whole chain. A number can have more than one route
    (`hasAdvancedRouting`). That means a failover, time-of-day or geographic routing. For such a number,
    `routeType` answers `409` and changes nothing, unless you also send `replaceRouting: true`.

    **The whole chain.** `routing` sets every route at once. It holds a first route, up to three
    failovers,
    time-of-day windows and geographic rules. We check each step by the same rules as the portal. Read
    `routing` from `GET`, change it and send it back. You cannot send `routing` with `routeType`.

    **Emergency address.** On a spare number the new address applies at once. On a number in use, we
    send it
    to the IPND record shortly after the call. The response shows `emergencyAddressChange` with
    `status: pending`. `emergencyAddressId` keeps the old address until the change is done. After that,
    `GET /numbers/{number}` shows the new one.

    **SMS delivery.** `smsDelivery` sets where a mobile number's inbound SMS are delivered. Any other
    number
    answers `422`. The portal's rules apply:

    - A field you leave out of `smsDelivery` keeps what is stored. `method: null` turns forwarding off.
      Messages are still received and stored.
    - `webhook` needs a public HTTPS `destination`. A private or reserved address is refused. `email`
    needs
      a valid email address. `teams` needs none: it sends each SMS to the number's Microsoft Teams links
      (`/numbers/{number}/teams-links`), and `teamsMode` says whether it takes one Teams user or many.
    - `teams` needs your confirmation, `teamsConfirmed: true`, that the text of messages to and from the
      number passes through Microsoft's Bot Framework service to reach Microsoft Teams, and that
    Microsoft may
      process it outside Australia. A request that turns Teams on, or that leaves a number on Teams with
    no
      confirmation on record, answers `422` on `smsDelivery.teamsConfirmed` without it, and nothing
    changes.
      A number already confirmed is not asked again. We record the confirmation with the key that gave
    it
      and when. Turning Teams off withdraws it.
    - We sign every webhook request. See the `SmsDelivery` schema.
    - For `yeastar`, send the `secret` set on the PBX. It is required while none is stored.
    - For `generic` and `3cx`, leave `secret` out. We generate one and return it once, as
      `smsDelivery.secret` in this answer. A retry with the same `Idempotency-Key` returns
      it again for 24 hours only, then answers `410`.
    - A blank `secret` keeps the stored one. Switching to `email`, `teams` or off removes it.
    - `secret` is write-only. A read never returns it.

    **A Res Line always has a number.** A route that takes away the last number ringing a Res Line
    answers
    `409` `res_line_needs_number` and changes nothing. `error.resLines` names each line. Send the
    request
    again with `resLineResolutions`, which holds a choice for each line. You can give the line a new
    number,
    move another of your numbers to it, suspend it or cancel it. We make the route and the choices
    together.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (UpdateNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateNumberResponse200
     """


    return (await asyncio_detailed(
        number=number,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
