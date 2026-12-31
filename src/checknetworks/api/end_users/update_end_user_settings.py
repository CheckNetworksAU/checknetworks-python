from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_end_user_settings_body import UpdateEndUserSettingsBody
from ...models.update_end_user_settings_response_200 import UpdateEndUserSettingsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: UpdateEndUserSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/end-users/{end_user}/settings".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateEndUserSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateEndUserSettingsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateEndUserSettingsResponse200]:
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
    body: UpdateEndUserSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserSettingsResponse200]:
    """ Change an End User's Settings

     >**Required Scope(s):** end-users:update

    Sets the end user's default for international calls to their lines. Use
    it, for example, after a scam-call complaint. It screens incoming calls
    only. It never affects an outgoing call, and never a 000 call. A field
    you leave out stays as it is. An archived end user is not changed, and
    the call answers 409.

    `billingSms: false` stops their billing texts when they ask you to. The
    switch on their page in the portal does the same. `true` starts them
    again. Their billing emails still go.

    `isBilled: false` stops billing them through the platform. Use it for an
    end user you bill some other way. `true` bills them again from their
    next bill. That bill covers its whole period, and never an earlier one.
    While you bill your end users, `true` answers 422 until every service of
    theirs has a retail price, a call plan or a markup that covers it. The
    error says what to set.

    `allowApiKeys: true` lets API keys limited to this end user work. You
    make those keys under API Keys in the portal. `false` refuses every call
    they make with `403 end_user_keys_off`. The keys are not revoked, and
    they work again when you send `true`. The token of the end user's own
    Entra MFA integration is not an API key, so `false` leaves it sending
    sign-in codes.

    `billingDay` moves the day of the month they are billed on, from the 1st
    to the 28th. An end user you have never billed takes it at once. Anyone
    else moves with their next bill, which has fees up to the new day only,
    and `pendingBillingDay` shows the move until then. To cancel it, send the
    `billingDay` they are on now. Any other day answers 422 while a move is
    waiting. An end user your PSA bills stays on the 1st, and another day
    answers 422.

    `addedServices` says when they are charged for a service added between
    two bills. Null goes back to your default.

    When one field is refused, none of the fields you sent are saved. Each
    change is in your Audit Log.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserSettingsResponse200]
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
    body: UpdateEndUserSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserSettingsResponse200 | None:
    """ Change an End User's Settings

     >**Required Scope(s):** end-users:update

    Sets the end user's default for international calls to their lines. Use
    it, for example, after a scam-call complaint. It screens incoming calls
    only. It never affects an outgoing call, and never a 000 call. A field
    you leave out stays as it is. An archived end user is not changed, and
    the call answers 409.

    `billingSms: false` stops their billing texts when they ask you to. The
    switch on their page in the portal does the same. `true` starts them
    again. Their billing emails still go.

    `isBilled: false` stops billing them through the platform. Use it for an
    end user you bill some other way. `true` bills them again from their
    next bill. That bill covers its whole period, and never an earlier one.
    While you bill your end users, `true` answers 422 until every service of
    theirs has a retail price, a call plan or a markup that covers it. The
    error says what to set.

    `allowApiKeys: true` lets API keys limited to this end user work. You
    make those keys under API Keys in the portal. `false` refuses every call
    they make with `403 end_user_keys_off`. The keys are not revoked, and
    they work again when you send `true`. The token of the end user's own
    Entra MFA integration is not an API key, so `false` leaves it sending
    sign-in codes.

    `billingDay` moves the day of the month they are billed on, from the 1st
    to the 28th. An end user you have never billed takes it at once. Anyone
    else moves with their next bill, which has fees up to the new day only,
    and `pendingBillingDay` shows the move until then. To cancel it, send the
    `billingDay` they are on now. Any other day answers 422 while a move is
    waiting. An end user your PSA bills stays on the 1st, and another day
    answers 422.

    `addedServices` says when they are charged for a service added between
    two bills. Null goes back to your default.

    When one field is refused, none of the fields you sent are saved. Each
    change is in your Audit Log.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserSettingsResponse200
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
    body: UpdateEndUserSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserSettingsResponse200]:
    """ Change an End User's Settings

     >**Required Scope(s):** end-users:update

    Sets the end user's default for international calls to their lines. Use
    it, for example, after a scam-call complaint. It screens incoming calls
    only. It never affects an outgoing call, and never a 000 call. A field
    you leave out stays as it is. An archived end user is not changed, and
    the call answers 409.

    `billingSms: false` stops their billing texts when they ask you to. The
    switch on their page in the portal does the same. `true` starts them
    again. Their billing emails still go.

    `isBilled: false` stops billing them through the platform. Use it for an
    end user you bill some other way. `true` bills them again from their
    next bill. That bill covers its whole period, and never an earlier one.
    While you bill your end users, `true` answers 422 until every service of
    theirs has a retail price, a call plan or a markup that covers it. The
    error says what to set.

    `allowApiKeys: true` lets API keys limited to this end user work. You
    make those keys under API Keys in the portal. `false` refuses every call
    they make with `403 end_user_keys_off`. The keys are not revoked, and
    they work again when you send `true`. The token of the end user's own
    Entra MFA integration is not an API key, so `false` leaves it sending
    sign-in codes.

    `billingDay` moves the day of the month they are billed on, from the 1st
    to the 28th. An end user you have never billed takes it at once. Anyone
    else moves with their next bill, which has fees up to the new day only,
    and `pendingBillingDay` shows the move until then. To cancel it, send the
    `billingDay` they are on now. Any other day answers 422 while a move is
    waiting. An end user your PSA bills stays on the 1st, and another day
    answers 422.

    `addedServices` says when they are charged for a service added between
    two bills. Null goes back to your default.

    When one field is refused, none of the fields you sent are saved. Each
    change is in your Audit Log.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserSettingsResponse200]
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
    body: UpdateEndUserSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserSettingsResponse200 | None:
    """ Change an End User's Settings

     >**Required Scope(s):** end-users:update

    Sets the end user's default for international calls to their lines. Use
    it, for example, after a scam-call complaint. It screens incoming calls
    only. It never affects an outgoing call, and never a 000 call. A field
    you leave out stays as it is. An archived end user is not changed, and
    the call answers 409.

    `billingSms: false` stops their billing texts when they ask you to. The
    switch on their page in the portal does the same. `true` starts them
    again. Their billing emails still go.

    `isBilled: false` stops billing them through the platform. Use it for an
    end user you bill some other way. `true` bills them again from their
    next bill. That bill covers its whole period, and never an earlier one.
    While you bill your end users, `true` answers 422 until every service of
    theirs has a retail price, a call plan or a markup that covers it. The
    error says what to set.

    `allowApiKeys: true` lets API keys limited to this end user work. You
    make those keys under API Keys in the portal. `false` refuses every call
    they make with `403 end_user_keys_off`. The keys are not revoked, and
    they work again when you send `true`. The token of the end user's own
    Entra MFA integration is not an API key, so `false` leaves it sending
    sign-in codes.

    `billingDay` moves the day of the month they are billed on, from the 1st
    to the 28th. An end user you have never billed takes it at once. Anyone
    else moves with their next bill, which has fees up to the new day only,
    and `pendingBillingDay` shows the move until then. To cancel it, send the
    `billingDay` they are on now. Any other day answers 422 while a move is
    waiting. An end user your PSA bills stays on the 1st, and another day
    answers 422.

    `addedServices` says when they are charged for a service added between
    two bills. Null goes back to your default.

    When one field is refused, none of the fields you sent are saved. Each
    change is in your Audit Log.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserSettingsResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
