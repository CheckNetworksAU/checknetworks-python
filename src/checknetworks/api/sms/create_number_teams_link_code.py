from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_number_teams_link_code_response_201 import CreateNumberTeamsLinkCodeResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    number: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/numbers/{number}/teams-links".format(number=quote(str(number), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateNumberTeamsLinkCodeResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateNumberTeamsLinkCodeResponse201.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateNumberTeamsLinkCodeResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateNumberTeamsLinkCodeResponse201 | Error]:
    """ Create a Teams Link Code

     >**Required Scope(s):** sms-delivery:update

    Makes a one-time code that links the number to a Microsoft Teams user or
    channel. We return the code once, here. Store it or pass it on now.

    - A Teams user sends the code to the CheckNetworks SMS app in a chat.
    - In a team channel, someone @mentions the app with the code.

    A code works once, for this number only, and expires after 24 hours.
    Each user or channel that redeems one appears in
    `GET /numbers/{number}/teams-links`. A `single` number (see `teamsMode`
    on `PUT /numbers/{number}/sms-delivery`) takes one user, and the app
    refuses a second until the first is unlinked. Channels are allowed in
    both modes. A number that is not a mobile number, or whose SMS delivery
    `method` is not `teams`, answers `422`: set the method first. A `shared`
    number with more than one linked user cannot be set to `single` until
    all but one are unlinked.

    A key limited to one end user makes codes only for a number that end
    user holds. Any other number answers `404`, as a missing one does.

    Args:
        number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateNumberTeamsLinkCodeResponse201 | Error]
     """


    kwargs = _get_kwargs(
        number=number,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> CreateNumberTeamsLinkCodeResponse201 | Error | None:
    """ Create a Teams Link Code

     >**Required Scope(s):** sms-delivery:update

    Makes a one-time code that links the number to a Microsoft Teams user or
    channel. We return the code once, here. Store it or pass it on now.

    - A Teams user sends the code to the CheckNetworks SMS app in a chat.
    - In a team channel, someone @mentions the app with the code.

    A code works once, for this number only, and expires after 24 hours.
    Each user or channel that redeems one appears in
    `GET /numbers/{number}/teams-links`. A `single` number (see `teamsMode`
    on `PUT /numbers/{number}/sms-delivery`) takes one user, and the app
    refuses a second until the first is unlinked. Channels are allowed in
    both modes. A number that is not a mobile number, or whose SMS delivery
    `method` is not `teams`, answers `422`: set the method first. A `shared`
    number with more than one linked user cannot be set to `single` until
    all but one are unlinked.

    A key limited to one end user makes codes only for a number that end
    user holds. Any other number answers `404`, as a missing one does.

    Args:
        number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateNumberTeamsLinkCodeResponse201 | Error
     """


    return sync_detailed(
        number=number,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateNumberTeamsLinkCodeResponse201 | Error]:
    """ Create a Teams Link Code

     >**Required Scope(s):** sms-delivery:update

    Makes a one-time code that links the number to a Microsoft Teams user or
    channel. We return the code once, here. Store it or pass it on now.

    - A Teams user sends the code to the CheckNetworks SMS app in a chat.
    - In a team channel, someone @mentions the app with the code.

    A code works once, for this number only, and expires after 24 hours.
    Each user or channel that redeems one appears in
    `GET /numbers/{number}/teams-links`. A `single` number (see `teamsMode`
    on `PUT /numbers/{number}/sms-delivery`) takes one user, and the app
    refuses a second until the first is unlinked. Channels are allowed in
    both modes. A number that is not a mobile number, or whose SMS delivery
    `method` is not `teams`, answers `422`: set the method first. A `shared`
    number with more than one linked user cannot be set to `single` until
    all but one are unlinked.

    A key limited to one end user makes codes only for a number that end
    user holds. Any other number answers `404`, as a missing one does.

    Args:
        number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateNumberTeamsLinkCodeResponse201 | Error]
     """


    kwargs = _get_kwargs(
        number=number,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    number: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> CreateNumberTeamsLinkCodeResponse201 | Error | None:
    """ Create a Teams Link Code

     >**Required Scope(s):** sms-delivery:update

    Makes a one-time code that links the number to a Microsoft Teams user or
    channel. We return the code once, here. Store it or pass it on now.

    - A Teams user sends the code to the CheckNetworks SMS app in a chat.
    - In a team channel, someone @mentions the app with the code.

    A code works once, for this number only, and expires after 24 hours.
    Each user or channel that redeems one appears in
    `GET /numbers/{number}/teams-links`. A `single` number (see `teamsMode`
    on `PUT /numbers/{number}/sms-delivery`) takes one user, and the app
    refuses a second until the first is unlinked. Channels are allowed in
    both modes. A number that is not a mobile number, or whose SMS delivery
    `method` is not `teams`, answers `422`: set the method first. A `shared`
    number with more than one linked user cannot be set to `single` until
    all but one are unlinked.

    A key limited to one end user makes codes only for a number that end
    user holds. Any other number answers `404`, as a missing one does.

    Args:
        number (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateNumberTeamsLinkCodeResponse201 | Error
     """


    return (await asyncio_detailed(
        number=number,
client=client,
idempotency_key=idempotency_key,

    )).parsed
