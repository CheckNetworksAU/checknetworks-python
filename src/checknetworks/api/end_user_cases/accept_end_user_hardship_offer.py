from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.accept_end_user_hardship_offer_body import AcceptEndUserHardshipOfferBody
from ...models.accept_end_user_hardship_offer_response_200 import AcceptEndUserHardshipOfferResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    case_id: UUID,
    *,
    body: AcceptEndUserHardshipOfferBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/hardship/{case_id}/offers/accept".format(end_user=quote(str(end_user), safe=""),case_id=quote(str(case_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AcceptEndUserHardshipOfferResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = AcceptEndUserHardshipOfferResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AcceptEndUserHardshipOfferResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AcceptEndUserHardshipOfferBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AcceptEndUserHardshipOfferResponse200 | Error]:
    """ Record an Accepted Hardship Offer

     >**Required Scope(s):** retail-cases:update

    Records that the end user told you they accept the open offer. The
    arrangement is `active` from `answeredOn`, and we send them the written
    confirmation. An end user can also accept in your end-user portal.

    Accepting an offer that includes `temporary_suspension` is their
    agreement to it. A case with no open offer answers 409.

    **Your obligations.** An answer recorded through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as one recorded in the portal. You are responsible for
    meeting them.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (AcceptEndUserHardshipOfferBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AcceptEndUserHardshipOfferResponse200 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
case_id=case_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AcceptEndUserHardshipOfferBody,
    idempotency_key: str | Unset = UNSET,

) -> AcceptEndUserHardshipOfferResponse200 | Error | None:
    """ Record an Accepted Hardship Offer

     >**Required Scope(s):** retail-cases:update

    Records that the end user told you they accept the open offer. The
    arrangement is `active` from `answeredOn`, and we send them the written
    confirmation. An end user can also accept in your end-user portal.

    Accepting an offer that includes `temporary_suspension` is their
    agreement to it. A case with no open offer answers 409.

    **Your obligations.** An answer recorded through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as one recorded in the portal. You are responsible for
    meeting them.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (AcceptEndUserHardshipOfferBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AcceptEndUserHardshipOfferResponse200 | Error
     """


    return sync_detailed(
        end_user=end_user,
case_id=case_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AcceptEndUserHardshipOfferBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AcceptEndUserHardshipOfferResponse200 | Error]:
    """ Record an Accepted Hardship Offer

     >**Required Scope(s):** retail-cases:update

    Records that the end user told you they accept the open offer. The
    arrangement is `active` from `answeredOn`, and we send them the written
    confirmation. An end user can also accept in your end-user portal.

    Accepting an offer that includes `temporary_suspension` is their
    agreement to it. A case with no open offer answers 409.

    **Your obligations.** An answer recorded through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as one recorded in the portal. You are responsible for
    meeting them.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (AcceptEndUserHardshipOfferBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AcceptEndUserHardshipOfferResponse200 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
case_id=case_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AcceptEndUserHardshipOfferBody,
    idempotency_key: str | Unset = UNSET,

) -> AcceptEndUserHardshipOfferResponse200 | Error | None:
    """ Record an Accepted Hardship Offer

     >**Required Scope(s):** retail-cases:update

    Records that the end user told you they accept the open offer. The
    arrangement is `active` from `answeredOn`, and we send them the written
    confirmation. An end user can also accept in your end-user portal.

    Accepting an offer that includes `temporary_suspension` is their
    agreement to it. A case with no open offer answers 409.

    **Your obligations.** An answer recorded through the API carries the same
    obligations under the Telecommunications (Financial Hardship) Industry
    Standard 2024 as one recorded in the portal. You are responsible for
    meeting them.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (AcceptEndUserHardshipOfferBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AcceptEndUserHardshipOfferResponse200 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
case_id=case_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
