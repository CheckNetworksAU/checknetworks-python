from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_verification_code_body import CreateEndUserVerificationCodeBody
from ...models.create_end_user_verification_code_response_202 import CreateEndUserVerificationCodeResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: CreateEndUserVerificationCodeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/verification-codes".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserVerificationCodeResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = CreateEndUserVerificationCodeResponse202.from_dict(response.json())



        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserVerificationCodeResponse202 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserVerificationCodeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserVerificationCodeResponse202 | Error]:
    """ Send an End User a Verification Code

     >**Required Scope(s):** end-users:update

    Sends a six digit code to the end user's own mobile (`sms`) or email.
    You use it to check that the person you are talking to controls that
    contact. You never supply the address. The code goes to the contact on
    file. While a family violence safety record is active on the end user,
    the code goes only to the record's agreed safe contact for that channel.
    If there is none, nothing is sent and the call answers 422.

    The SMS goes from one of your approved SMS senders. With more than one,
    name it in `smsFrom`. The email goes in your branding.

    The code is advisory. A right code records `lastVerifiedAt` on the end
    user, and no other call needs it. The code expires in 10 minutes. We send
    at most five codes to one end user in an hour, and the call answers 429
    after that. We audit each send with the reason and this key's name,
    never the code.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserVerificationCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserVerificationCodeResponse202 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserVerificationCodeBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserVerificationCodeResponse202 | Error | None:
    """ Send an End User a Verification Code

     >**Required Scope(s):** end-users:update

    Sends a six digit code to the end user's own mobile (`sms`) or email.
    You use it to check that the person you are talking to controls that
    contact. You never supply the address. The code goes to the contact on
    file. While a family violence safety record is active on the end user,
    the code goes only to the record's agreed safe contact for that channel.
    If there is none, nothing is sent and the call answers 422.

    The SMS goes from one of your approved SMS senders. With more than one,
    name it in `smsFrom`. The email goes in your branding.

    The code is advisory. A right code records `lastVerifiedAt` on the end
    user, and no other call needs it. The code expires in 10 minutes. We send
    at most five codes to one end user in an hour, and the call answers 429
    after that. We audit each send with the reason and this key's name,
    never the code.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserVerificationCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserVerificationCodeResponse202 | Error
     """


    return sync_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserVerificationCodeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserVerificationCodeResponse202 | Error]:
    """ Send an End User a Verification Code

     >**Required Scope(s):** end-users:update

    Sends a six digit code to the end user's own mobile (`sms`) or email.
    You use it to check that the person you are talking to controls that
    contact. You never supply the address. The code goes to the contact on
    file. While a family violence safety record is active on the end user,
    the code goes only to the record's agreed safe contact for that channel.
    If there is none, nothing is sent and the call answers 422.

    The SMS goes from one of your approved SMS senders. With more than one,
    name it in `smsFrom`. The email goes in your branding.

    The code is advisory. A right code records `lastVerifiedAt` on the end
    user, and no other call needs it. The code expires in 10 minutes. We send
    at most five codes to one end user in an hour, and the call answers 429
    after that. We audit each send with the reason and this key's name,
    never the code.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserVerificationCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserVerificationCodeResponse202 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserVerificationCodeBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserVerificationCodeResponse202 | Error | None:
    """ Send an End User a Verification Code

     >**Required Scope(s):** end-users:update

    Sends a six digit code to the end user's own mobile (`sms`) or email.
    You use it to check that the person you are talking to controls that
    contact. You never supply the address. The code goes to the contact on
    file. While a family violence safety record is active on the end user,
    the code goes only to the record's agreed safe contact for that channel.
    If there is none, nothing is sent and the call answers 422.

    The SMS goes from one of your approved SMS senders. With more than one,
    name it in `smsFrom`. The email goes in your branding.

    The code is advisory. A right code records `lastVerifiedAt` on the end
    user, and no other call needs it. The code expires in 10 minutes. We send
    at most five codes to one end user in an hour, and the call answers 429
    after that. We audit each send with the reason and this key's name,
    never the code.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserVerificationCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserVerificationCodeResponse202 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
