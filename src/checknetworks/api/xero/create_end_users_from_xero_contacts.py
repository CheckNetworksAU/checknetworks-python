from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_users_from_xero_contacts_body import CreateEndUsersFromXeroContactsBody
from ...models.create_end_users_from_xero_contacts_response_201 import CreateEndUsersFromXeroContactsResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateEndUsersFromXeroContactsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/integrations/xero/contacts/end-users",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CreateEndUsersFromXeroContactsResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUsersFromXeroContactsResponse201.from_dict(response.json())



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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CreateEndUsersFromXeroContactsResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateEndUsersFromXeroContactsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUsersFromXeroContactsResponse201 | Error]:
    """ Create End Users from Xero Contacts

     >**Required Scope(s):** integrations:update, end-users:create

    Create an end user from each contact you name in your Xero organisation
    (see Search Xero Contacts), linked to that contact, as the portal's
    Create End Users from Xero does. Each is a business, named after the
    contact, with its email and, when it is a valid ABN, its tax number. Each
    gets the welcome email, as any new end user does, and its invoices,
    credit notes and payments go to the contact from then on.

    A contact already linked to one of your end users, archived in Xero, or
    not found is passed over and listed in `skipped`, so sending the same
    list again makes no second end user.

    Up to 50 contacts a call. Answers `409` while the account has no working
    Xero connection.

    The contacts are read from Xero one at a time, in the order sent. If
    Xero fails part way, the end users already made stand (each has had its
    welcome email): the answer is still `201`, with them in `created`, the
    failure in `error`, and the contact it failed on and every one after it
    in `notTried`. Send the list again to finish: the ones made are passed
    over. If Xero fails before any end user is made, the answer is the error
    alone, as for any other Xero call.

    Args:
        idempotency_key (str | Unset):
        body (CreateEndUsersFromXeroContactsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUsersFromXeroContactsResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: CreateEndUsersFromXeroContactsBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUsersFromXeroContactsResponse201 | Error | None:
    """ Create End Users from Xero Contacts

     >**Required Scope(s):** integrations:update, end-users:create

    Create an end user from each contact you name in your Xero organisation
    (see Search Xero Contacts), linked to that contact, as the portal's
    Create End Users from Xero does. Each is a business, named after the
    contact, with its email and, when it is a valid ABN, its tax number. Each
    gets the welcome email, as any new end user does, and its invoices,
    credit notes and payments go to the contact from then on.

    A contact already linked to one of your end users, archived in Xero, or
    not found is passed over and listed in `skipped`, so sending the same
    list again makes no second end user.

    Up to 50 contacts a call. Answers `409` while the account has no working
    Xero connection.

    The contacts are read from Xero one at a time, in the order sent. If
    Xero fails part way, the end users already made stand (each has had its
    welcome email): the answer is still `201`, with them in `created`, the
    failure in `error`, and the contact it failed on and every one after it
    in `notTried`. Send the list again to finish: the ones made are passed
    over. If Xero fails before any end user is made, the answer is the error
    alone, as for any other Xero call.

    Args:
        idempotency_key (str | Unset):
        body (CreateEndUsersFromXeroContactsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUsersFromXeroContactsResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateEndUsersFromXeroContactsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUsersFromXeroContactsResponse201 | Error]:
    """ Create End Users from Xero Contacts

     >**Required Scope(s):** integrations:update, end-users:create

    Create an end user from each contact you name in your Xero organisation
    (see Search Xero Contacts), linked to that contact, as the portal's
    Create End Users from Xero does. Each is a business, named after the
    contact, with its email and, when it is a valid ABN, its tax number. Each
    gets the welcome email, as any new end user does, and its invoices,
    credit notes and payments go to the contact from then on.

    A contact already linked to one of your end users, archived in Xero, or
    not found is passed over and listed in `skipped`, so sending the same
    list again makes no second end user.

    Up to 50 contacts a call. Answers `409` while the account has no working
    Xero connection.

    The contacts are read from Xero one at a time, in the order sent. If
    Xero fails part way, the end users already made stand (each has had its
    welcome email): the answer is still `201`, with them in `created`, the
    failure in `error`, and the contact it failed on and every one after it
    in `notTried`. Send the list again to finish: the ones made are passed
    over. If Xero fails before any end user is made, the answer is the error
    alone, as for any other Xero call.

    Args:
        idempotency_key (str | Unset):
        body (CreateEndUsersFromXeroContactsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUsersFromXeroContactsResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateEndUsersFromXeroContactsBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUsersFromXeroContactsResponse201 | Error | None:
    """ Create End Users from Xero Contacts

     >**Required Scope(s):** integrations:update, end-users:create

    Create an end user from each contact you name in your Xero organisation
    (see Search Xero Contacts), linked to that contact, as the portal's
    Create End Users from Xero does. Each is a business, named after the
    contact, with its email and, when it is a valid ABN, its tax number. Each
    gets the welcome email, as any new end user does, and its invoices,
    credit notes and payments go to the contact from then on.

    A contact already linked to one of your end users, archived in Xero, or
    not found is passed over and listed in `skipped`, so sending the same
    list again makes no second end user.

    Up to 50 contacts a call. Answers `409` while the account has no working
    Xero connection.

    The contacts are read from Xero one at a time, in the order sent. If
    Xero fails part way, the end users already made stand (each has had its
    welcome email): the answer is still `201`, with them in `created`, the
    failure in `error`, and the contact it failed on and every one after it
    in `notTried`. Send the list again to finish: the ones made are passed
    over. If Xero fails before any end user is made, the answer is the error
    alone, as for any other Xero call.

    Args:
        idempotency_key (str | Unset):
        body (CreateEndUsersFromXeroContactsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUsersFromXeroContactsResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
