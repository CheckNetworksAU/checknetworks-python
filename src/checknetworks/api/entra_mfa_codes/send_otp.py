from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.send_otp_body import SendOtpBody
from ...models.send_otp_response_200 import SendOtpResponse200
from typing import cast



def _get_kwargs(
    *,
    body: SendOtpBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/otp",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SendOtpResponse200 | None:
    if response.status_code == 200:
        response_200 = SendOtpResponse200.from_dict(response.json())



        return response_200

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if response.status_code == 504:
        response_504 = Error.from_dict(response.json())



        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SendOtpResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SendOtpBody,

) -> Response[Error | SendOtpResponse200]:
    """ Send an Entra MFA Code

     >**Required Scope(s):** otp:send

    Sends one Microsoft Entra ID sign-in code, by SMS or voice call. The
    adapter in your Entra tenant calls this for each code Entra asks for,
    with the token of one integration, issued by
    `POST /otp-integrations/{integrationId}/token`. That token sends codes for
    its integration only. Any other token is refused with `403`, even one
    holding `otp:send`. A key limited to one end user sends only for that end
    user's integrations.

    We answer within 1.5 seconds, as Entra needs. A code we accept answers
    `200` with `result.status` `accepted` and our `id`. Every other answer is
    an error, whose `code` says why, with our `id` for the request when we
    recorded one:

    | Status | `code` | Meaning |
    |---|---|---|
    | 400 | `bad_request` | The body was wrong. `fields` says how. |
    | 400 | `content` | `message` does not hold `otp`, or is longer than two SMS parts. |
    | 400 | `tenant_mismatch` | `tenantId` is not the integration's tenant. |
    | 422 | `paused` | The integration is paused. |
    | 422 | `destination_not_allowed` | The number is not one codes may go to: an Australian mobile, for
    a voice code an Australian landline (02, 03, 07, 08), or a mobile (for a voice code, a mobile or
    landline) in a country added to the integration. A premium-rate, shared-cost, personal or freephone
    number never is. |
    | 422 | `cap_reached` | The integration has sent its `monthlyCap` this month. |
    | 422 | `sender_blocked` | The integration's sender may not send now, or, for a voice code, the
    number it calls from may not call. One reason is that it is on the Do Not Carry List. |
    | 422 | `credit_hold` | A voice code while your account's voice calls are on hold under its spend
    controls. |
    | 422 | `not_available` | Voice codes are not available, or no shared number is set for SMS codes. |
    | 429 | `velocity_destination` | Too many codes to this number in a short time. |
    | 429 | `velocity_integration` | Too many codes from the integration in a short time. |
    | 429 | `rate_limited` | Your key's own rate limit, which every call has. |
    | 502 | `send_failed` | We could not send it this time. |
    | 504 | `send_timed_out` | We could not tell in time whether it was sent. |

    `nonce` is the request's key: there is no `Idempotency-Key`. A request
    that repeats an integration's `nonce` sends nothing more, and answers with
    the first request's outcome.

    An SMS code is listed in `GET /sms` and a voice code in
    `GET /voice/cdrs`, each with `origin` set to `entra_otp`. Each digit of
    the code's text reads `*` there, in exports and in webhooks. Codes are
    charged as any SMS or call is.

    Args:
        body (SendOtpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendOtpResponse200]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: SendOtpBody,

) -> Error | SendOtpResponse200 | None:
    """ Send an Entra MFA Code

     >**Required Scope(s):** otp:send

    Sends one Microsoft Entra ID sign-in code, by SMS or voice call. The
    adapter in your Entra tenant calls this for each code Entra asks for,
    with the token of one integration, issued by
    `POST /otp-integrations/{integrationId}/token`. That token sends codes for
    its integration only. Any other token is refused with `403`, even one
    holding `otp:send`. A key limited to one end user sends only for that end
    user's integrations.

    We answer within 1.5 seconds, as Entra needs. A code we accept answers
    `200` with `result.status` `accepted` and our `id`. Every other answer is
    an error, whose `code` says why, with our `id` for the request when we
    recorded one:

    | Status | `code` | Meaning |
    |---|---|---|
    | 400 | `bad_request` | The body was wrong. `fields` says how. |
    | 400 | `content` | `message` does not hold `otp`, or is longer than two SMS parts. |
    | 400 | `tenant_mismatch` | `tenantId` is not the integration's tenant. |
    | 422 | `paused` | The integration is paused. |
    | 422 | `destination_not_allowed` | The number is not one codes may go to: an Australian mobile, for
    a voice code an Australian landline (02, 03, 07, 08), or a mobile (for a voice code, a mobile or
    landline) in a country added to the integration. A premium-rate, shared-cost, personal or freephone
    number never is. |
    | 422 | `cap_reached` | The integration has sent its `monthlyCap` this month. |
    | 422 | `sender_blocked` | The integration's sender may not send now, or, for a voice code, the
    number it calls from may not call. One reason is that it is on the Do Not Carry List. |
    | 422 | `credit_hold` | A voice code while your account's voice calls are on hold under its spend
    controls. |
    | 422 | `not_available` | Voice codes are not available, or no shared number is set for SMS codes. |
    | 429 | `velocity_destination` | Too many codes to this number in a short time. |
    | 429 | `velocity_integration` | Too many codes from the integration in a short time. |
    | 429 | `rate_limited` | Your key's own rate limit, which every call has. |
    | 502 | `send_failed` | We could not send it this time. |
    | 504 | `send_timed_out` | We could not tell in time whether it was sent. |

    `nonce` is the request's key: there is no `Idempotency-Key`. A request
    that repeats an integration's `nonce` sends nothing more, and answers with
    the first request's outcome.

    An SMS code is listed in `GET /sms` and a voice code in
    `GET /voice/cdrs`, each with `origin` set to `entra_otp`. Each digit of
    the code's text reads `*` there, in exports and in webhooks. Codes are
    charged as any SMS or call is.

    Args:
        body (SendOtpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendOtpResponse200
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SendOtpBody,

) -> Response[Error | SendOtpResponse200]:
    """ Send an Entra MFA Code

     >**Required Scope(s):** otp:send

    Sends one Microsoft Entra ID sign-in code, by SMS or voice call. The
    adapter in your Entra tenant calls this for each code Entra asks for,
    with the token of one integration, issued by
    `POST /otp-integrations/{integrationId}/token`. That token sends codes for
    its integration only. Any other token is refused with `403`, even one
    holding `otp:send`. A key limited to one end user sends only for that end
    user's integrations.

    We answer within 1.5 seconds, as Entra needs. A code we accept answers
    `200` with `result.status` `accepted` and our `id`. Every other answer is
    an error, whose `code` says why, with our `id` for the request when we
    recorded one:

    | Status | `code` | Meaning |
    |---|---|---|
    | 400 | `bad_request` | The body was wrong. `fields` says how. |
    | 400 | `content` | `message` does not hold `otp`, or is longer than two SMS parts. |
    | 400 | `tenant_mismatch` | `tenantId` is not the integration's tenant. |
    | 422 | `paused` | The integration is paused. |
    | 422 | `destination_not_allowed` | The number is not one codes may go to: an Australian mobile, for
    a voice code an Australian landline (02, 03, 07, 08), or a mobile (for a voice code, a mobile or
    landline) in a country added to the integration. A premium-rate, shared-cost, personal or freephone
    number never is. |
    | 422 | `cap_reached` | The integration has sent its `monthlyCap` this month. |
    | 422 | `sender_blocked` | The integration's sender may not send now, or, for a voice code, the
    number it calls from may not call. One reason is that it is on the Do Not Carry List. |
    | 422 | `credit_hold` | A voice code while your account's voice calls are on hold under its spend
    controls. |
    | 422 | `not_available` | Voice codes are not available, or no shared number is set for SMS codes. |
    | 429 | `velocity_destination` | Too many codes to this number in a short time. |
    | 429 | `velocity_integration` | Too many codes from the integration in a short time. |
    | 429 | `rate_limited` | Your key's own rate limit, which every call has. |
    | 502 | `send_failed` | We could not send it this time. |
    | 504 | `send_timed_out` | We could not tell in time whether it was sent. |

    `nonce` is the request's key: there is no `Idempotency-Key`. A request
    that repeats an integration's `nonce` sends nothing more, and answers with
    the first request's outcome.

    An SMS code is listed in `GET /sms` and a voice code in
    `GET /voice/cdrs`, each with `origin` set to `entra_otp`. Each digit of
    the code's text reads `*` there, in exports and in webhooks. Codes are
    charged as any SMS or call is.

    Args:
        body (SendOtpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendOtpResponse200]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SendOtpBody,

) -> Error | SendOtpResponse200 | None:
    """ Send an Entra MFA Code

     >**Required Scope(s):** otp:send

    Sends one Microsoft Entra ID sign-in code, by SMS or voice call. The
    adapter in your Entra tenant calls this for each code Entra asks for,
    with the token of one integration, issued by
    `POST /otp-integrations/{integrationId}/token`. That token sends codes for
    its integration only. Any other token is refused with `403`, even one
    holding `otp:send`. A key limited to one end user sends only for that end
    user's integrations.

    We answer within 1.5 seconds, as Entra needs. A code we accept answers
    `200` with `result.status` `accepted` and our `id`. Every other answer is
    an error, whose `code` says why, with our `id` for the request when we
    recorded one:

    | Status | `code` | Meaning |
    |---|---|---|
    | 400 | `bad_request` | The body was wrong. `fields` says how. |
    | 400 | `content` | `message` does not hold `otp`, or is longer than two SMS parts. |
    | 400 | `tenant_mismatch` | `tenantId` is not the integration's tenant. |
    | 422 | `paused` | The integration is paused. |
    | 422 | `destination_not_allowed` | The number is not one codes may go to: an Australian mobile, for
    a voice code an Australian landline (02, 03, 07, 08), or a mobile (for a voice code, a mobile or
    landline) in a country added to the integration. A premium-rate, shared-cost, personal or freephone
    number never is. |
    | 422 | `cap_reached` | The integration has sent its `monthlyCap` this month. |
    | 422 | `sender_blocked` | The integration's sender may not send now, or, for a voice code, the
    number it calls from may not call. One reason is that it is on the Do Not Carry List. |
    | 422 | `credit_hold` | A voice code while your account's voice calls are on hold under its spend
    controls. |
    | 422 | `not_available` | Voice codes are not available, or no shared number is set for SMS codes. |
    | 429 | `velocity_destination` | Too many codes to this number in a short time. |
    | 429 | `velocity_integration` | Too many codes from the integration in a short time. |
    | 429 | `rate_limited` | Your key's own rate limit, which every call has. |
    | 502 | `send_failed` | We could not send it this time. |
    | 504 | `send_timed_out` | We could not tell in time whether it was sent. |

    `nonce` is the request's key: there is no `Idempotency-Key`. A request
    that repeats an integration's `nonce` sends nothing more, and answers with
    the first request's outcome.

    An SMS code is listed in `GET /sms` and a voice code in
    `GET /voice/cdrs`, each with `origin` set to `entra_otp`. Each digit of
    the code's text reads `*` there, in exports and in webhooks. Codes are
    charged as any SMS or call is.

    Args:
        body (SendOtpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendOtpResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
