from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_portal_session_body import CreateEndUserPortalSessionBody
from ...models.create_end_user_portal_session_response_201 import CreateEndUserPortalSessionResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: CreateEndUserPortalSessionBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/portal-sessions".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CreateEndUserPortalSessionResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUserPortalSessionResponse201.from_dict(response.json())



        return response_201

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CreateEndUserPortalSessionResponse201 | Error]:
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
    body: CreateEndUserPortalSessionBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserPortalSessionResponse201 | Error]:
    """ Sign an End User In to the End-User Portal

     >**Required Scope(s):** end-users:sign-in

    A link that signs one of the end user's logins in to your end-user
    portal and opens the page you choose: their dashboard, their bills, one
    bill, one service or their support tickets. Send the end user to it from
    your own app, for example to pay by card or direct debit, which only the
    end-user portal takes.

    The link works once, for 5 minutes, on your portal's own domain.
    Opening it shows a page with a **Continue to your portal** button, and
    only pressing the button uses the link, so a mail scanner or link
    preview that fetches it leaves it working. It replaces the password
    only: when the login has two-factor on, the portal
    asks for the code first, and no page opens until it is given
    (`twoFactor` says so). It signs in as `portalUser`, one of the end
    user's active logins (see List End-User Logins). There is no default:
    always name the login.

    With `returnUrl`, the end user is sent there once signed in (after the
    two-factor code, when asked for) instead of to `landing`. It must be an
    `https` address on your own website's host or your end-user portal's
    domain; any other is a `422`.

    Refused with `403` and the code `no_end_user_portal_access` when the end
    user cannot use the portal: the portal is off or has no domain, the end
    user is archived, or they have no active login. A `portalUser`,
    `invoiceId` or `assignmentId` that is not theirs is a `422`.

    Each link is recorded in the end user's activity, naming the API key
    and the login.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPortalSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserPortalSessionResponse201 | Error]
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
    body: CreateEndUserPortalSessionBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserPortalSessionResponse201 | Error | None:
    """ Sign an End User In to the End-User Portal

     >**Required Scope(s):** end-users:sign-in

    A link that signs one of the end user's logins in to your end-user
    portal and opens the page you choose: their dashboard, their bills, one
    bill, one service or their support tickets. Send the end user to it from
    your own app, for example to pay by card or direct debit, which only the
    end-user portal takes.

    The link works once, for 5 minutes, on your portal's own domain.
    Opening it shows a page with a **Continue to your portal** button, and
    only pressing the button uses the link, so a mail scanner or link
    preview that fetches it leaves it working. It replaces the password
    only: when the login has two-factor on, the portal
    asks for the code first, and no page opens until it is given
    (`twoFactor` says so). It signs in as `portalUser`, one of the end
    user's active logins (see List End-User Logins). There is no default:
    always name the login.

    With `returnUrl`, the end user is sent there once signed in (after the
    two-factor code, when asked for) instead of to `landing`. It must be an
    `https` address on your own website's host or your end-user portal's
    domain; any other is a `422`.

    Refused with `403` and the code `no_end_user_portal_access` when the end
    user cannot use the portal: the portal is off or has no domain, the end
    user is archived, or they have no active login. A `portalUser`,
    `invoiceId` or `assignmentId` that is not theirs is a `422`.

    Each link is recorded in the end user's activity, naming the API key
    and the login.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPortalSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserPortalSessionResponse201 | Error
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
    body: CreateEndUserPortalSessionBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserPortalSessionResponse201 | Error]:
    """ Sign an End User In to the End-User Portal

     >**Required Scope(s):** end-users:sign-in

    A link that signs one of the end user's logins in to your end-user
    portal and opens the page you choose: their dashboard, their bills, one
    bill, one service or their support tickets. Send the end user to it from
    your own app, for example to pay by card or direct debit, which only the
    end-user portal takes.

    The link works once, for 5 minutes, on your portal's own domain.
    Opening it shows a page with a **Continue to your portal** button, and
    only pressing the button uses the link, so a mail scanner or link
    preview that fetches it leaves it working. It replaces the password
    only: when the login has two-factor on, the portal
    asks for the code first, and no page opens until it is given
    (`twoFactor` says so). It signs in as `portalUser`, one of the end
    user's active logins (see List End-User Logins). There is no default:
    always name the login.

    With `returnUrl`, the end user is sent there once signed in (after the
    two-factor code, when asked for) instead of to `landing`. It must be an
    `https` address on your own website's host or your end-user portal's
    domain; any other is a `422`.

    Refused with `403` and the code `no_end_user_portal_access` when the end
    user cannot use the portal: the portal is off or has no domain, the end
    user is archived, or they have no active login. A `portalUser`,
    `invoiceId` or `assignmentId` that is not theirs is a `422`.

    Each link is recorded in the end user's activity, naming the API key
    and the login.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPortalSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserPortalSessionResponse201 | Error]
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
    body: CreateEndUserPortalSessionBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserPortalSessionResponse201 | Error | None:
    """ Sign an End User In to the End-User Portal

     >**Required Scope(s):** end-users:sign-in

    A link that signs one of the end user's logins in to your end-user
    portal and opens the page you choose: their dashboard, their bills, one
    bill, one service or their support tickets. Send the end user to it from
    your own app, for example to pay by card or direct debit, which only the
    end-user portal takes.

    The link works once, for 5 minutes, on your portal's own domain.
    Opening it shows a page with a **Continue to your portal** button, and
    only pressing the button uses the link, so a mail scanner or link
    preview that fetches it leaves it working. It replaces the password
    only: when the login has two-factor on, the portal
    asks for the code first, and no page opens until it is given
    (`twoFactor` says so). It signs in as `portalUser`, one of the end
    user's active logins (see List End-User Logins). There is no default:
    always name the login.

    With `returnUrl`, the end user is sent there once signed in (after the
    two-factor code, when asked for) instead of to `landing`. It must be an
    `https` address on your own website's host or your end-user portal's
    domain; any other is a `422`.

    Refused with `403` and the code `no_end_user_portal_access` when the end
    user cannot use the portal: the portal is off or has no domain, the end
    user is archived, or they have no active login. A `portalUser`,
    `invoiceId` or `assignmentId` that is not theirs is a `422`.

    Each link is recorded in the end user's activity, naming the API key
    and the login.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPortalSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserPortalSessionResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
