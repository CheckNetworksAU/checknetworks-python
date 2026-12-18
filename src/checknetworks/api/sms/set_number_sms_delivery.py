from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_number_sms_delivery_response_200 import SetNumberSmsDeliveryResponse200
from ...models.sms_delivery_input import SmsDeliveryInput
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    number: str,
    *,
    body: SmsDeliveryInput,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/numbers/{number}/sms-delivery".format(number=quote(str(number), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetNumberSmsDeliveryResponse200 | None:
    if response.status_code == 200:
        response_200 = SetNumberSmsDeliveryResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetNumberSmsDeliveryResponse200]:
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
    body: SmsDeliveryInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetNumberSmsDeliveryResponse200]:
    """ Set SMS Delivery

     >**Required Scope(s):** sms-delivery:update

    Sets where a mobile number's inbound SMS are delivered. It needs only
    `sms-delivery:update`, so a key that may not change the number's calls
    can still set it. `smsDelivery` on `PATCH /numbers/{number}` sets the same
    thing under `voice:update`. Any other number answers `422`. The portal's
    rules apply:

    - A field you leave out keeps what is stored. `method: null` turns
      forwarding off. Messages are still received and stored.
    - `webhook` needs a public HTTPS `destination`. A private or reserved
      address is refused. `email` needs a valid email address.
    - `teams` needs no `destination`. It sends each SMS to the Microsoft
      Teams users and channels linked to the number. Link them with a code
      from `POST /numbers/{number}/teams-links`. `teamsMode` is `single` for
      one Teams user or `shared` for any number of users. Channels can be
      linked in both.
    - `teams` needs your confirmation, `teamsConfirmed: true`, that the text
      of messages to and from the number passes through Microsoft's Bot
      Framework service to reach Microsoft Teams, and that Microsoft may
      process it outside Australia. A request that turns Teams on, or that
      leaves a number on Teams with no confirmation on record, answers `422`
      on `teamsConfirmed` without it, and nothing changes. A number already
      confirmed is not asked again. We record the confirmation with the key
      that gave it and when. Turning Teams off withdraws it, so turning it on
      again needs it again.
    - We sign every webhook request. See the `SmsDelivery` schema.
    - For `yeastar`, send the `secret` set on the PBX. It is required while
      none is stored.
    - For `generic` and `3cx`, leave `secret` out. We generate one and return
      it once, as `secret` in this answer. A retry with the same
      `Idempotency-Key` returns it again for 24 hours only, then answers
      `410`.
    - A blank `secret` keeps the stored one. Switching to `email`, `teams`
      or off removes it.
    - `secret` is write-only. A read never returns it.

    A key limited to one end user sets only a number that end user holds.
    Any other number answers `404`, as a missing one does, and is unchanged.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (SmsDeliveryInput): Where a mobile number's inbound SMS are delivered. A field you
            leave out keeps what is stored. `method: null` turns forwarding off. Messages are still
            received and stored.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetNumberSmsDeliveryResponse200]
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
    body: SmsDeliveryInput,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetNumberSmsDeliveryResponse200 | None:
    """ Set SMS Delivery

     >**Required Scope(s):** sms-delivery:update

    Sets where a mobile number's inbound SMS are delivered. It needs only
    `sms-delivery:update`, so a key that may not change the number's calls
    can still set it. `smsDelivery` on `PATCH /numbers/{number}` sets the same
    thing under `voice:update`. Any other number answers `422`. The portal's
    rules apply:

    - A field you leave out keeps what is stored. `method: null` turns
      forwarding off. Messages are still received and stored.
    - `webhook` needs a public HTTPS `destination`. A private or reserved
      address is refused. `email` needs a valid email address.
    - `teams` needs no `destination`. It sends each SMS to the Microsoft
      Teams users and channels linked to the number. Link them with a code
      from `POST /numbers/{number}/teams-links`. `teamsMode` is `single` for
      one Teams user or `shared` for any number of users. Channels can be
      linked in both.
    - `teams` needs your confirmation, `teamsConfirmed: true`, that the text
      of messages to and from the number passes through Microsoft's Bot
      Framework service to reach Microsoft Teams, and that Microsoft may
      process it outside Australia. A request that turns Teams on, or that
      leaves a number on Teams with no confirmation on record, answers `422`
      on `teamsConfirmed` without it, and nothing changes. A number already
      confirmed is not asked again. We record the confirmation with the key
      that gave it and when. Turning Teams off withdraws it, so turning it on
      again needs it again.
    - We sign every webhook request. See the `SmsDelivery` schema.
    - For `yeastar`, send the `secret` set on the PBX. It is required while
      none is stored.
    - For `generic` and `3cx`, leave `secret` out. We generate one and return
      it once, as `secret` in this answer. A retry with the same
      `Idempotency-Key` returns it again for 24 hours only, then answers
      `410`.
    - A blank `secret` keeps the stored one. Switching to `email`, `teams`
      or off removes it.
    - `secret` is write-only. A read never returns it.

    A key limited to one end user sets only a number that end user holds.
    Any other number answers `404`, as a missing one does, and is unchanged.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (SmsDeliveryInput): Where a mobile number's inbound SMS are delivered. A field you
            leave out keeps what is stored. `method: null` turns forwarding off. Messages are still
            received and stored.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetNumberSmsDeliveryResponse200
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
    body: SmsDeliveryInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetNumberSmsDeliveryResponse200]:
    """ Set SMS Delivery

     >**Required Scope(s):** sms-delivery:update

    Sets where a mobile number's inbound SMS are delivered. It needs only
    `sms-delivery:update`, so a key that may not change the number's calls
    can still set it. `smsDelivery` on `PATCH /numbers/{number}` sets the same
    thing under `voice:update`. Any other number answers `422`. The portal's
    rules apply:

    - A field you leave out keeps what is stored. `method: null` turns
      forwarding off. Messages are still received and stored.
    - `webhook` needs a public HTTPS `destination`. A private or reserved
      address is refused. `email` needs a valid email address.
    - `teams` needs no `destination`. It sends each SMS to the Microsoft
      Teams users and channels linked to the number. Link them with a code
      from `POST /numbers/{number}/teams-links`. `teamsMode` is `single` for
      one Teams user or `shared` for any number of users. Channels can be
      linked in both.
    - `teams` needs your confirmation, `teamsConfirmed: true`, that the text
      of messages to and from the number passes through Microsoft's Bot
      Framework service to reach Microsoft Teams, and that Microsoft may
      process it outside Australia. A request that turns Teams on, or that
      leaves a number on Teams with no confirmation on record, answers `422`
      on `teamsConfirmed` without it, and nothing changes. A number already
      confirmed is not asked again. We record the confirmation with the key
      that gave it and when. Turning Teams off withdraws it, so turning it on
      again needs it again.
    - We sign every webhook request. See the `SmsDelivery` schema.
    - For `yeastar`, send the `secret` set on the PBX. It is required while
      none is stored.
    - For `generic` and `3cx`, leave `secret` out. We generate one and return
      it once, as `secret` in this answer. A retry with the same
      `Idempotency-Key` returns it again for 24 hours only, then answers
      `410`.
    - A blank `secret` keeps the stored one. Switching to `email`, `teams`
      or off removes it.
    - `secret` is write-only. A read never returns it.

    A key limited to one end user sets only a number that end user holds.
    Any other number answers `404`, as a missing one does, and is unchanged.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (SmsDeliveryInput): Where a mobile number's inbound SMS are delivered. A field you
            leave out keeps what is stored. `method: null` turns forwarding off. Messages are still
            received and stored.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetNumberSmsDeliveryResponse200]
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
    body: SmsDeliveryInput,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetNumberSmsDeliveryResponse200 | None:
    """ Set SMS Delivery

     >**Required Scope(s):** sms-delivery:update

    Sets where a mobile number's inbound SMS are delivered. It needs only
    `sms-delivery:update`, so a key that may not change the number's calls
    can still set it. `smsDelivery` on `PATCH /numbers/{number}` sets the same
    thing under `voice:update`. Any other number answers `422`. The portal's
    rules apply:

    - A field you leave out keeps what is stored. `method: null` turns
      forwarding off. Messages are still received and stored.
    - `webhook` needs a public HTTPS `destination`. A private or reserved
      address is refused. `email` needs a valid email address.
    - `teams` needs no `destination`. It sends each SMS to the Microsoft
      Teams users and channels linked to the number. Link them with a code
      from `POST /numbers/{number}/teams-links`. `teamsMode` is `single` for
      one Teams user or `shared` for any number of users. Channels can be
      linked in both.
    - `teams` needs your confirmation, `teamsConfirmed: true`, that the text
      of messages to and from the number passes through Microsoft's Bot
      Framework service to reach Microsoft Teams, and that Microsoft may
      process it outside Australia. A request that turns Teams on, or that
      leaves a number on Teams with no confirmation on record, answers `422`
      on `teamsConfirmed` without it, and nothing changes. A number already
      confirmed is not asked again. We record the confirmation with the key
      that gave it and when. Turning Teams off withdraws it, so turning it on
      again needs it again.
    - We sign every webhook request. See the `SmsDelivery` schema.
    - For `yeastar`, send the `secret` set on the PBX. It is required while
      none is stored.
    - For `generic` and `3cx`, leave `secret` out. We generate one and return
      it once, as `secret` in this answer. A retry with the same
      `Idempotency-Key` returns it again for 24 hours only, then answers
      `410`.
    - A blank `secret` keeps the stored one. Switching to `email`, `teams`
      or off removes it.
    - `secret` is write-only. A read never returns it.

    A key limited to one end user sets only a number that end user holds.
    Any other number answers `404`, as a missing one does, and is unchanged.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (SmsDeliveryInput): Where a mobile number's inbound SMS are delivered. A field you
            leave out keeps what is stored. `method: null` turns forwarding off. Messages are still
            received and stored.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetNumberSmsDeliveryResponse200
     """


    return (await asyncio_detailed(
        number=number,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
