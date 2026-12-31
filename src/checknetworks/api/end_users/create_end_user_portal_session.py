from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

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



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserPortalSessionResponse201 | Error | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserPortalSessionResponse201 | Error]:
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

    Returns a link that signs one of the end user's logins in to your
    end-user portal. The link opens the page you choose. That can be their
    dashboard, their bills, one bill, one service, their support tickets,
    their payment methods or their request for hardship assistance.
    Send the end user to it from your own app. For example, send them there
    to pay by card or direct debit, which only the end-user portal takes.

    The link works once, for 5 minutes, on your portal's own domain.
    Opening it shows a page with a **Continue to your portal** button. Only
    pressing the button uses the link. A mail scanner or link preview that
    fetches the link leaves it working.

    The link replaces the password only. When the login has two-factor on,
    the portal asks for the code first, and no page opens until the end user
    gives it. `twoFactor` tells you this.

    It signs in as `portalUser`, one of the end user's active logins. See
    List End-User Logins. There is no default, so always name the login.

    With `returnUrl`, we send the end user there once they are signed in,
    instead of to `landing`. If the portal asks for a two-factor code, that
    comes first. `returnUrl` must be an `https` address on your own
    website's host or your end-user portal's domain. Any other answers
    `422`.

    The call answers `403` with the code `no_end_user_portal_access` when
    the end user cannot use the portal. That happens when the portal is off
    or has no domain, the portal is not open to end users yet (you have not
    published both your complaints process and your DFV statement and filled
    in a support phone and hours, see `endUserAccess` on `GET /compliance/dfv-statement`), the end user
    is
    archived, or they have no active login. A link made before you
    unpublished either text stops working too. A `portalUser`, `invoiceId` or `assignmentId` that is not
    theirs
    answers `422`.

    A `landing` whose page would not open for that login answers `422` on
    `landing`, and no link is made. `dashboard` opens for every login.

    - `bills`, `bill`, `payment-methods` and `hardship` need the login's
      Billing permission. All but `hardship` also need you to bill your end
      users through us, and your PSA not to bill this one.
    - `service` needs the login's Services permission.
    - `tickets` needs you to take tickets from your end users.

    A bill still in draft is not the end user's yet, so its `invoiceId`
    answers `422`.

    We record each link in the end user's activity, naming the API key and
    the login.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPortalSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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

    Returns a link that signs one of the end user's logins in to your
    end-user portal. The link opens the page you choose. That can be their
    dashboard, their bills, one bill, one service, their support tickets,
    their payment methods or their request for hardship assistance.
    Send the end user to it from your own app. For example, send them there
    to pay by card or direct debit, which only the end-user portal takes.

    The link works once, for 5 minutes, on your portal's own domain.
    Opening it shows a page with a **Continue to your portal** button. Only
    pressing the button uses the link. A mail scanner or link preview that
    fetches the link leaves it working.

    The link replaces the password only. When the login has two-factor on,
    the portal asks for the code first, and no page opens until the end user
    gives it. `twoFactor` tells you this.

    It signs in as `portalUser`, one of the end user's active logins. See
    List End-User Logins. There is no default, so always name the login.

    With `returnUrl`, we send the end user there once they are signed in,
    instead of to `landing`. If the portal asks for a two-factor code, that
    comes first. `returnUrl` must be an `https` address on your own
    website's host or your end-user portal's domain. Any other answers
    `422`.

    The call answers `403` with the code `no_end_user_portal_access` when
    the end user cannot use the portal. That happens when the portal is off
    or has no domain, the portal is not open to end users yet (you have not
    published both your complaints process and your DFV statement and filled
    in a support phone and hours, see `endUserAccess` on `GET /compliance/dfv-statement`), the end user
    is
    archived, or they have no active login. A link made before you
    unpublished either text stops working too. A `portalUser`, `invoiceId` or `assignmentId` that is not
    theirs
    answers `422`.

    A `landing` whose page would not open for that login answers `422` on
    `landing`, and no link is made. `dashboard` opens for every login.

    - `bills`, `bill`, `payment-methods` and `hardship` need the login's
      Billing permission. All but `hardship` also need you to bill your end
      users through us, and your PSA not to bill this one.
    - `service` needs the login's Services permission.
    - `tickets` needs you to take tickets from your end users.

    A bill still in draft is not the end user's yet, so its `invoiceId`
    answers `422`.

    We record each link in the end user's activity, naming the API key and
    the login.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPortalSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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

    Returns a link that signs one of the end user's logins in to your
    end-user portal. The link opens the page you choose. That can be their
    dashboard, their bills, one bill, one service, their support tickets,
    their payment methods or their request for hardship assistance.
    Send the end user to it from your own app. For example, send them there
    to pay by card or direct debit, which only the end-user portal takes.

    The link works once, for 5 minutes, on your portal's own domain.
    Opening it shows a page with a **Continue to your portal** button. Only
    pressing the button uses the link. A mail scanner or link preview that
    fetches the link leaves it working.

    The link replaces the password only. When the login has two-factor on,
    the portal asks for the code first, and no page opens until the end user
    gives it. `twoFactor` tells you this.

    It signs in as `portalUser`, one of the end user's active logins. See
    List End-User Logins. There is no default, so always name the login.

    With `returnUrl`, we send the end user there once they are signed in,
    instead of to `landing`. If the portal asks for a two-factor code, that
    comes first. `returnUrl` must be an `https` address on your own
    website's host or your end-user portal's domain. Any other answers
    `422`.

    The call answers `403` with the code `no_end_user_portal_access` when
    the end user cannot use the portal. That happens when the portal is off
    or has no domain, the portal is not open to end users yet (you have not
    published both your complaints process and your DFV statement and filled
    in a support phone and hours, see `endUserAccess` on `GET /compliance/dfv-statement`), the end user
    is
    archived, or they have no active login. A link made before you
    unpublished either text stops working too. A `portalUser`, `invoiceId` or `assignmentId` that is not
    theirs
    answers `422`.

    A `landing` whose page would not open for that login answers `422` on
    `landing`, and no link is made. `dashboard` opens for every login.

    - `bills`, `bill`, `payment-methods` and `hardship` need the login's
      Billing permission. All but `hardship` also need you to bill your end
      users through us, and your PSA not to bill this one.
    - `service` needs the login's Services permission.
    - `tickets` needs you to take tickets from your end users.

    A bill still in draft is not the end user's yet, so its `invoiceId`
    answers `422`.

    We record each link in the end user's activity, naming the API key and
    the login.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPortalSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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

    Returns a link that signs one of the end user's logins in to your
    end-user portal. The link opens the page you choose. That can be their
    dashboard, their bills, one bill, one service, their support tickets,
    their payment methods or their request for hardship assistance.
    Send the end user to it from your own app. For example, send them there
    to pay by card or direct debit, which only the end-user portal takes.

    The link works once, for 5 minutes, on your portal's own domain.
    Opening it shows a page with a **Continue to your portal** button. Only
    pressing the button uses the link. A mail scanner or link preview that
    fetches the link leaves it working.

    The link replaces the password only. When the login has two-factor on,
    the portal asks for the code first, and no page opens until the end user
    gives it. `twoFactor` tells you this.

    It signs in as `portalUser`, one of the end user's active logins. See
    List End-User Logins. There is no default, so always name the login.

    With `returnUrl`, we send the end user there once they are signed in,
    instead of to `landing`. If the portal asks for a two-factor code, that
    comes first. `returnUrl` must be an `https` address on your own
    website's host or your end-user portal's domain. Any other answers
    `422`.

    The call answers `403` with the code `no_end_user_portal_access` when
    the end user cannot use the portal. That happens when the portal is off
    or has no domain, the portal is not open to end users yet (you have not
    published both your complaints process and your DFV statement and filled
    in a support phone and hours, see `endUserAccess` on `GET /compliance/dfv-statement`), the end user
    is
    archived, or they have no active login. A link made before you
    unpublished either text stops working too. A `portalUser`, `invoiceId` or `assignmentId` that is not
    theirs
    answers `422`.

    A `landing` whose page would not open for that login answers `422` on
    `landing`, and no link is made. `dashboard` opens for every login.

    - `bills`, `bill`, `payment-methods` and `hardship` need the login's
      Billing permission. All but `hardship` also need you to bill your end
      users through us, and your PSA not to bill this one.
    - `service` needs the login's Services permission.
    - `tickets` needs you to take tickets from your end users.

    A bill still in draft is not the end user's yet, so its `invoiceId`
    answers `422`.

    We record each link in the end user's activity, naming the API key and
    the login.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPortalSessionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserPortalSessionResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
