from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.link_xero_contact_body import LinkXeroContactBody
from ...models.link_xero_contact_response_200 import LinkXeroContactResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: LinkXeroContactBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/end-users/{end_user}/xero-contact".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | LinkXeroContactResponse200 | None:
    if response.status_code == 200:
        response_200 = LinkXeroContactResponse200.from_dict(response.json())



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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | LinkXeroContactResponse200]:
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
    body: LinkXeroContactBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | LinkXeroContactResponse200]:
    """ Link Xero Contact

     >**Required Scope(s):** integrations:update

    Links an end user to a contact in your Xero organisation. Their
    invoices, credit notes and payments then go to that contact. Entries
    waiting on a contact for them are sent on the next push.

    - Send `contactId` to link a contact you chose. See Search Xero
      Contacts. A contact Xero does not have answers `422`.
    - Send `create: true` to create them in Xero instead. As the portal
      does, a contact with their number, or exactly their name, is linked
      and no second one is made. An archived contact answers `422`.

    It answers `409` while the account has no working Xero connection.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (LinkXeroContactBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LinkXeroContactResponse200]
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
    body: LinkXeroContactBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | LinkXeroContactResponse200 | None:
    """ Link Xero Contact

     >**Required Scope(s):** integrations:update

    Links an end user to a contact in your Xero organisation. Their
    invoices, credit notes and payments then go to that contact. Entries
    waiting on a contact for them are sent on the next push.

    - Send `contactId` to link a contact you chose. See Search Xero
      Contacts. A contact Xero does not have answers `422`.
    - Send `create: true` to create them in Xero instead. As the portal
      does, a contact with their number, or exactly their name, is linked
      and no second one is made. An archived contact answers `422`.

    It answers `409` while the account has no working Xero connection.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (LinkXeroContactBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LinkXeroContactResponse200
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
    body: LinkXeroContactBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | LinkXeroContactResponse200]:
    """ Link Xero Contact

     >**Required Scope(s):** integrations:update

    Links an end user to a contact in your Xero organisation. Their
    invoices, credit notes and payments then go to that contact. Entries
    waiting on a contact for them are sent on the next push.

    - Send `contactId` to link a contact you chose. See Search Xero
      Contacts. A contact Xero does not have answers `422`.
    - Send `create: true` to create them in Xero instead. As the portal
      does, a contact with their number, or exactly their name, is linked
      and no second one is made. An archived contact answers `422`.

    It answers `409` while the account has no working Xero connection.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (LinkXeroContactBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LinkXeroContactResponse200]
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
    body: LinkXeroContactBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | LinkXeroContactResponse200 | None:
    """ Link Xero Contact

     >**Required Scope(s):** integrations:update

    Links an end user to a contact in your Xero organisation. Their
    invoices, credit notes and payments then go to that contact. Entries
    waiting on a contact for them are sent on the next push.

    - Send `contactId` to link a contact you chose. See Search Xero
      Contacts. A contact Xero does not have answers `422`.
    - Send `create: true` to create them in Xero instead. As the portal
      does, a contact with their number, or exactly their name, is linked
      and no second one is made. An archived contact answers `422`.

    It answers `409` while the account has no working Xero connection.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (LinkXeroContactBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LinkXeroContactResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
