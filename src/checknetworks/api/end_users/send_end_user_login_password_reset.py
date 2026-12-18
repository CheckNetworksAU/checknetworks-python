from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.send_end_user_login_password_reset_response_200 import SendEndUserLoginPasswordResetResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    login_id: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/logins/{login_id}/password-reset".format(end_user=quote(str(end_user), safe=""),login_id=quote(str(login_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SendEndUserLoginPasswordResetResponse200 | None:
    if response.status_code == 200:
        response_200 = SendEndUserLoginPasswordResetResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SendEndUserLoginPasswordResetResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendEndUserLoginPasswordResetResponse200]:
    """ Send an End User Login a Password Reset

     >**Required Scope(s):** end-users:update, end-users:sign-in

    Emails the login a password reset link, in your brand. Use it when the
    end user is locked out. No call ever sets a password.

    When we sent a link a moment ago, `sent` is false. That link is still
    live, and we send no second one.

    Where the end user has a family violence safety record, the link goes to
    the safe contact on it, and `outcome` is `sent_to_safe_contact`. When
    the agreed contact method allows no email, we hold the link. Then
    `outcome` is `held`, `sent` is false, and we alert our staff to contact
    them the agreed way.

    It answers 409 when your end-user portal is off or has no domain yet.

    Args:
        end_user (str):
        login_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendEndUserLoginPasswordResetResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
login_id=login_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendEndUserLoginPasswordResetResponse200 | None:
    """ Send an End User Login a Password Reset

     >**Required Scope(s):** end-users:update, end-users:sign-in

    Emails the login a password reset link, in your brand. Use it when the
    end user is locked out. No call ever sets a password.

    When we sent a link a moment ago, `sent` is false. That link is still
    live, and we send no second one.

    Where the end user has a family violence safety record, the link goes to
    the safe contact on it, and `outcome` is `sent_to_safe_contact`. When
    the agreed contact method allows no email, we hold the link. Then
    `outcome` is `held`, `sent` is false, and we alert our staff to contact
    them the agreed way.

    It answers 409 when your end-user portal is off or has no domain yet.

    Args:
        end_user (str):
        login_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendEndUserLoginPasswordResetResponse200
     """


    return sync_detailed(
        end_user=end_user,
login_id=login_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SendEndUserLoginPasswordResetResponse200]:
    """ Send an End User Login a Password Reset

     >**Required Scope(s):** end-users:update, end-users:sign-in

    Emails the login a password reset link, in your brand. Use it when the
    end user is locked out. No call ever sets a password.

    When we sent a link a moment ago, `sent` is false. That link is still
    live, and we send no second one.

    Where the end user has a family violence safety record, the link goes to
    the safe contact on it, and `outcome` is `sent_to_safe_contact`. When
    the agreed contact method allows no email, we hold the link. Then
    `outcome` is `held`, `sent` is false, and we alert our staff to contact
    them the agreed way.

    It answers 409 when your end-user portal is off or has no domain yet.

    Args:
        end_user (str):
        login_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SendEndUserLoginPasswordResetResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
login_id=login_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | SendEndUserLoginPasswordResetResponse200 | None:
    """ Send an End User Login a Password Reset

     >**Required Scope(s):** end-users:update, end-users:sign-in

    Emails the login a password reset link, in your brand. Use it when the
    end user is locked out. No call ever sets a password.

    When we sent a link a moment ago, `sent` is false. That link is still
    live, and we send no second one.

    Where the end user has a family violence safety record, the link goes to
    the safe contact on it, and `outcome` is `sent_to_safe_contact`. When
    the agreed contact method allows no email, we hold the link. Then
    `outcome` is `held`, `sent` is false, and we alert our staff to contact
    them the agreed way.

    It answers 409 when your end-user portal is off or has no domain yet.

    Args:
        end_user (str):
        login_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SendEndUserLoginPasswordResetResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
login_id=login_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
