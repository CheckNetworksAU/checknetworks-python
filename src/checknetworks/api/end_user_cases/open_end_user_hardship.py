from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.open_end_user_hardship_body import OpenEndUserHardshipBody
from ...models.open_end_user_hardship_response_201 import OpenEndUserHardshipResponse201
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: OpenEndUserHardshipBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/hardship".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | OpenEndUserHardshipResponse201 | None:
    if response.status_code == 201:
        response_201 = OpenEndUserHardshipResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | OpenEndUserHardshipResponse201]:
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
    body: OpenEndUserHardshipBody,
    idempotency_key: str,

) -> Response[Error | OpenEndUserHardshipResponse201]:
    """ Open a Hardship Case

     >**Required Scope(s):** retail-cases:update

    Records an arrangement agreed with the end user (`status: active`), or
    an application to assess (`status: proposed`), which then has an
    assessment deadline in business days on your calendar. The end user is
    sent the acknowledgement or the written confirmation under your brand,
    as from the portal. `options` must be ones you offer
    (/retail/hardship-options); a payment plan needs `instalmentAmount` and
    `instalmentCount`, and fee or debt relief `reliefAmount`.

    An end user has one case at a time: while one is under assessment
    (`proposed`) or `active`, opening another answers `409` and sends
    nothing. Assess or close that case first. Send an `Idempotency-Key`: it
    is required, so a retry after a timeout replays the first answer and
    never opens a second case or sends a second notice.

    **Your obligations.** Opening a case through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as opening it in the portal. You are responsible for
    meeting them, and the case is recorded as made by the user who created
    the API key.

    Args:
        end_user (str):
        idempotency_key (str):
        body (OpenEndUserHardshipBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpenEndUserHardshipResponse201]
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
    body: OpenEndUserHardshipBody,
    idempotency_key: str,

) -> Error | OpenEndUserHardshipResponse201 | None:
    """ Open a Hardship Case

     >**Required Scope(s):** retail-cases:update

    Records an arrangement agreed with the end user (`status: active`), or
    an application to assess (`status: proposed`), which then has an
    assessment deadline in business days on your calendar. The end user is
    sent the acknowledgement or the written confirmation under your brand,
    as from the portal. `options` must be ones you offer
    (/retail/hardship-options); a payment plan needs `instalmentAmount` and
    `instalmentCount`, and fee or debt relief `reliefAmount`.

    An end user has one case at a time: while one is under assessment
    (`proposed`) or `active`, opening another answers `409` and sends
    nothing. Assess or close that case first. Send an `Idempotency-Key`: it
    is required, so a retry after a timeout replays the first answer and
    never opens a second case or sends a second notice.

    **Your obligations.** Opening a case through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as opening it in the portal. You are responsible for
    meeting them, and the case is recorded as made by the user who created
    the API key.

    Args:
        end_user (str):
        idempotency_key (str):
        body (OpenEndUserHardshipBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpenEndUserHardshipResponse201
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
    body: OpenEndUserHardshipBody,
    idempotency_key: str,

) -> Response[Error | OpenEndUserHardshipResponse201]:
    """ Open a Hardship Case

     >**Required Scope(s):** retail-cases:update

    Records an arrangement agreed with the end user (`status: active`), or
    an application to assess (`status: proposed`), which then has an
    assessment deadline in business days on your calendar. The end user is
    sent the acknowledgement or the written confirmation under your brand,
    as from the portal. `options` must be ones you offer
    (/retail/hardship-options); a payment plan needs `instalmentAmount` and
    `instalmentCount`, and fee or debt relief `reliefAmount`.

    An end user has one case at a time: while one is under assessment
    (`proposed`) or `active`, opening another answers `409` and sends
    nothing. Assess or close that case first. Send an `Idempotency-Key`: it
    is required, so a retry after a timeout replays the first answer and
    never opens a second case or sends a second notice.

    **Your obligations.** Opening a case through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as opening it in the portal. You are responsible for
    meeting them, and the case is recorded as made by the user who created
    the API key.

    Args:
        end_user (str):
        idempotency_key (str):
        body (OpenEndUserHardshipBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OpenEndUserHardshipResponse201]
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
    body: OpenEndUserHardshipBody,
    idempotency_key: str,

) -> Error | OpenEndUserHardshipResponse201 | None:
    """ Open a Hardship Case

     >**Required Scope(s):** retail-cases:update

    Records an arrangement agreed with the end user (`status: active`), or
    an application to assess (`status: proposed`), which then has an
    assessment deadline in business days on your calendar. The end user is
    sent the acknowledgement or the written confirmation under your brand,
    as from the portal. `options` must be ones you offer
    (/retail/hardship-options); a payment plan needs `instalmentAmount` and
    `instalmentCount`, and fee or debt relief `reliefAmount`.

    An end user has one case at a time: while one is under assessment
    (`proposed`) or `active`, opening another answers `409` and sends
    nothing. Assess or close that case first. Send an `Idempotency-Key`: it
    is required, so a retry after a timeout replays the first answer and
    never opens a second case or sends a second notice.

    **Your obligations.** Opening a case through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as opening it in the portal. You are responsible for
    meeting them, and the case is recorded as made by the user who created
    the API key.

    Args:
        end_user (str):
        idempotency_key (str):
        body (OpenEndUserHardshipBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OpenEndUserHardshipResponse201
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
