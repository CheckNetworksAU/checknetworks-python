from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.unlink_number_teams_link_response_200 import UnlinkNumberTeamsLinkResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    number: str,
    link_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/numbers/{number}/teams-links/{link_id}".format(number=quote(str(number), safe=""),link_id=quote(str(link_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UnlinkNumberTeamsLinkResponse200 | None:
    if response.status_code == 200:
        response_200 = UnlinkNumberTeamsLinkResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UnlinkNumberTeamsLinkResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    number: str,
    link_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UnlinkNumberTeamsLinkResponse200]:
    """ Unlink a Teams User or Channel

     >**Required Scope(s):** sms-delivery:update

    Stops the number's SMS reaching a Teams user or channel. The link then
    reads `unlinked` and leaves the list. On a `single` number another user
    can then link with a new code. To link the same user or channel again,
    make a new code.

    A link that is not on this number, or is already unlinked, answers `404`.
    A key limited to one end user unlinks only on a number that end user
    holds. Any other number answers `404`, as a missing one does.

    Args:
        number (str):
        link_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UnlinkNumberTeamsLinkResponse200]
     """


    kwargs = _get_kwargs(
        number=number,
link_id=link_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    number: str,
    link_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | UnlinkNumberTeamsLinkResponse200 | None:
    """ Unlink a Teams User or Channel

     >**Required Scope(s):** sms-delivery:update

    Stops the number's SMS reaching a Teams user or channel. The link then
    reads `unlinked` and leaves the list. On a `single` number another user
    can then link with a new code. To link the same user or channel again,
    make a new code.

    A link that is not on this number, or is already unlinked, answers `404`.
    A key limited to one end user unlinks only on a number that end user
    holds. Any other number answers `404`, as a missing one does.

    Args:
        number (str):
        link_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UnlinkNumberTeamsLinkResponse200
     """


    return sync_detailed(
        number=number,
link_id=link_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    number: str,
    link_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UnlinkNumberTeamsLinkResponse200]:
    """ Unlink a Teams User or Channel

     >**Required Scope(s):** sms-delivery:update

    Stops the number's SMS reaching a Teams user or channel. The link then
    reads `unlinked` and leaves the list. On a `single` number another user
    can then link with a new code. To link the same user or channel again,
    make a new code.

    A link that is not on this number, or is already unlinked, answers `404`.
    A key limited to one end user unlinks only on a number that end user
    holds. Any other number answers `404`, as a missing one does.

    Args:
        number (str):
        link_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UnlinkNumberTeamsLinkResponse200]
     """


    kwargs = _get_kwargs(
        number=number,
link_id=link_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    number: str,
    link_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | UnlinkNumberTeamsLinkResponse200 | None:
    """ Unlink a Teams User or Channel

     >**Required Scope(s):** sms-delivery:update

    Stops the number's SMS reaching a Teams user or channel. The link then
    reads `unlinked` and leaves the list. On a `single` number another user
    can then link with a new code. To link the same user or channel again,
    make a new code.

    A link that is not on this number, or is already unlinked, answers `404`.
    A key limited to one end user unlinks only on a number that end user
    holds. Any other number answers `404`, as a missing one does.

    Args:
        number (str):
        link_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UnlinkNumberTeamsLinkResponse200
     """


    return (await asyncio_detailed(
        number=number,
link_id=link_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
