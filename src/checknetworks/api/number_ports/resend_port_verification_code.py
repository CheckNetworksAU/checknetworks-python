from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.resend_port_verification_code_response_200 import ResendPortVerificationCodeResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    reference: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ports/{reference}/verification-code".format(reference=quote(str(reference), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ResendPortVerificationCodeResponse200 | None:
    if response.status_code == 200:
        response_200 = ResendPortVerificationCodeResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ResendPortVerificationCodeResponse200]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ResendPortVerificationCodeResponse200]:
    """ Resend a Mobile Port's Verification Code

     >**Required Scope(s):** voice:update

    Sends a fresh verification code to the mobile number being ported, when
    the last one lapsed or never arrived. The port stays waiting for the
    code (`ppv_sent`). A code lasts **30 minutes**. The new one replaces the
    old, which no longer works.

    We count the five wrong codes a port can take across every code sent. A
    resend does not give more tries. `verificationCode.attemptsRemaining` on
    the port says how many are left. Resends count against your API rate
    limit like any other write.

    A port can be sent **five** codes in all, the first included, at least a
    minute apart, whoever asks for them. A resend within a minute of the last
    code is a `429` with `Retry-After`, and sends nothing. A sixth code is a
    422 on `reference`: withdraw the port and submit a new one if the holder
    still needs a code.

    A port that is not a mobile port waiting for its code is a 422 on
    `reference`. So is a number the code cannot be sent to. The message says
    why.

    Args:
        reference (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResendPortVerificationCodeResponse200]
     """


    kwargs = _get_kwargs(
        reference=reference,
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
    idempotency_key: str | Unset = UNSET,

) -> Error | ResendPortVerificationCodeResponse200 | None:
    """ Resend a Mobile Port's Verification Code

     >**Required Scope(s):** voice:update

    Sends a fresh verification code to the mobile number being ported, when
    the last one lapsed or never arrived. The port stays waiting for the
    code (`ppv_sent`). A code lasts **30 minutes**. The new one replaces the
    old, which no longer works.

    We count the five wrong codes a port can take across every code sent. A
    resend does not give more tries. `verificationCode.attemptsRemaining` on
    the port says how many are left. Resends count against your API rate
    limit like any other write.

    A port can be sent **five** codes in all, the first included, at least a
    minute apart, whoever asks for them. A resend within a minute of the last
    code is a `429` with `Retry-After`, and sends nothing. A sixth code is a
    422 on `reference`: withdraw the port and submit a new one if the holder
    still needs a code.

    A port that is not a mobile port waiting for its code is a 422 on
    `reference`. So is a number the code cannot be sent to. The message says
    why.

    Args:
        reference (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResendPortVerificationCodeResponse200
     """


    return sync_detailed(
        reference=reference,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ResendPortVerificationCodeResponse200]:
    """ Resend a Mobile Port's Verification Code

     >**Required Scope(s):** voice:update

    Sends a fresh verification code to the mobile number being ported, when
    the last one lapsed or never arrived. The port stays waiting for the
    code (`ppv_sent`). A code lasts **30 minutes**. The new one replaces the
    old, which no longer works.

    We count the five wrong codes a port can take across every code sent. A
    resend does not give more tries. `verificationCode.attemptsRemaining` on
    the port says how many are left. Resends count against your API rate
    limit like any other write.

    A port can be sent **five** codes in all, the first included, at least a
    minute apart, whoever asks for them. A resend within a minute of the last
    code is a `429` with `Retry-After`, and sends nothing. A sixth code is a
    422 on `reference`: withdraw the port and submit a new one if the holder
    still needs a code.

    A port that is not a mobile port waiting for its code is a 422 on
    `reference`. So is a number the code cannot be sent to. The message says
    why.

    Args:
        reference (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResendPortVerificationCodeResponse200]
     """


    kwargs = _get_kwargs(
        reference=reference,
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
    idempotency_key: str | Unset = UNSET,

) -> Error | ResendPortVerificationCodeResponse200 | None:
    """ Resend a Mobile Port's Verification Code

     >**Required Scope(s):** voice:update

    Sends a fresh verification code to the mobile number being ported, when
    the last one lapsed or never arrived. The port stays waiting for the
    code (`ppv_sent`). A code lasts **30 minutes**. The new one replaces the
    old, which no longer works.

    We count the five wrong codes a port can take across every code sent. A
    resend does not give more tries. `verificationCode.attemptsRemaining` on
    the port says how many are left. Resends count against your API rate
    limit like any other write.

    A port can be sent **five** codes in all, the first included, at least a
    minute apart, whoever asks for them. A resend within a minute of the last
    code is a `429` with `Retry-After`, and sends nothing. A sixth code is a
    422 on `reference`: withdraw the port and submit a new one if the holder
    still needs a code.

    A port that is not a mobile port waiting for its code is a 422 on
    `reference`. So is a number the code cannot be sent to. The message says
    why.

    Args:
        reference (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResendPortVerificationCodeResponse200
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,
idempotency_key=idempotency_key,

    )).parsed
