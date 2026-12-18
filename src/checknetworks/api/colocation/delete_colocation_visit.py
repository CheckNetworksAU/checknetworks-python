from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_colocation_visit_response_200 import DeleteColocationVisitResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    id: UUID,
    visit_id: UUID,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/colocation/services/{id}/visits/{visit_id}".format(id=quote(str(id), safe=""),visit_id=quote(str(visit_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DeleteColocationVisitResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteColocationVisitResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DeleteColocationVisitResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    visit_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[DeleteColocationVisitResponse200 | Error]:
    """ Withdraw a colocation site visit

     >**Required Scope(s):** colocation:create

    Withdraws a visit that is `requested` or `approved`, as the portal's
    **Withdraw** does, and notes it on its ticket. The answer is the visit,
    now `withdrawn`. To change the day or the people, withdraw it and ask
    again.

    Another account's service, or a visit not on it, answers `404`. A visit
    declined or already withdrawn answers `409`.

    Args:
        id (UUID):
        visit_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteColocationVisitResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
visit_id=visit_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    id: UUID,
    visit_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> DeleteColocationVisitResponse200 | Error | None:
    """ Withdraw a colocation site visit

     >**Required Scope(s):** colocation:create

    Withdraws a visit that is `requested` or `approved`, as the portal's
    **Withdraw** does, and notes it on its ticket. The answer is the visit,
    now `withdrawn`. To change the day or the people, withdraw it and ask
    again.

    Another account's service, or a visit not on it, answers `404`. A visit
    declined or already withdrawn answers `409`.

    Args:
        id (UUID):
        visit_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteColocationVisitResponse200 | Error
     """


    return sync_detailed(
        id=id,
visit_id=visit_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    id: UUID,
    visit_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[DeleteColocationVisitResponse200 | Error]:
    """ Withdraw a colocation site visit

     >**Required Scope(s):** colocation:create

    Withdraws a visit that is `requested` or `approved`, as the portal's
    **Withdraw** does, and notes it on its ticket. The answer is the visit,
    now `withdrawn`. To change the day or the people, withdraw it and ask
    again.

    Another account's service, or a visit not on it, answers `404`. A visit
    declined or already withdrawn answers `409`.

    Args:
        id (UUID):
        visit_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteColocationVisitResponse200 | Error]
     """


    kwargs = _get_kwargs(
        id=id,
visit_id=visit_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    id: UUID,
    visit_id: UUID,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> DeleteColocationVisitResponse200 | Error | None:
    """ Withdraw a colocation site visit

     >**Required Scope(s):** colocation:create

    Withdraws a visit that is `requested` or `approved`, as the portal's
    **Withdraw** does, and notes it on its ticket. The answer is the visit,
    now `withdrawn`. To change the day or the people, withdraw it and ask
    again.

    Another account's service, or a visit not on it, answers `404`. A visit
    declined or already withdrawn answers `409`.

    Args:
        id (UUID):
        visit_id (UUID):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteColocationVisitResponse200 | Error
     """


    return (await asyncio_detailed(
        id=id,
visit_id=visit_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
