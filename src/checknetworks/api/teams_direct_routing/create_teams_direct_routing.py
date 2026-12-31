from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_teams_direct_routing_body import CreateTeamsDirectRoutingBody
from ...models.create_teams_direct_routing_response_201 import CreateTeamsDirectRoutingResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateTeamsDirectRoutingBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/teams-direct-routing",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateTeamsDirectRoutingResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateTeamsDirectRoutingResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateTeamsDirectRoutingResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateTeamsDirectRoutingBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateTeamsDirectRoutingResponse201 | Error]:
    """ Order a Teams Direct Routing Service

     >**Required Scope(s):** voice:create

    Orders a Teams Direct Routing service: a name, a label and a channel
    limit. Its SIP settings are the ones Microsoft requires, so none are
    chosen here.

    The label is the first part of each of the service's domains, one per
    site, such as `contoso.qld.teams.checknetworks.tel`. It is 3 to 40
    lowercase letters, digits and hyphens, starting and ending with a letter
    or digit. A label any service has ever had, including a closed one, is a
    422: labels are never reused.

    **The service bills from now**: each channel of the limit monthly, and
    its calls as usage. Next, add each domain in `sites` to your Microsoft
    365 tenant and send the TXT value Microsoft gives for each with `PUT
    /teams-direct-routing/{label}/verification/{site}`.

    `externalRef` and `metadata` are yours to set, as on a line. A reference
    another of your trunks, lines or services holds is a 422, and no service
    is ordered. So is one an open bundle holds for a trunk it will set up. A
    retry after a lost answer can find the service with `GET
    /teams-direct-routing?externalRef=`.

    An account that may not order Teams Direct Routing answers 403.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTeamsDirectRoutingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateTeamsDirectRoutingResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: CreateTeamsDirectRoutingBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateTeamsDirectRoutingResponse201 | Error | None:
    """ Order a Teams Direct Routing Service

     >**Required Scope(s):** voice:create

    Orders a Teams Direct Routing service: a name, a label and a channel
    limit. Its SIP settings are the ones Microsoft requires, so none are
    chosen here.

    The label is the first part of each of the service's domains, one per
    site, such as `contoso.qld.teams.checknetworks.tel`. It is 3 to 40
    lowercase letters, digits and hyphens, starting and ending with a letter
    or digit. A label any service has ever had, including a closed one, is a
    422: labels are never reused.

    **The service bills from now**: each channel of the limit monthly, and
    its calls as usage. Next, add each domain in `sites` to your Microsoft
    365 tenant and send the TXT value Microsoft gives for each with `PUT
    /teams-direct-routing/{label}/verification/{site}`.

    `externalRef` and `metadata` are yours to set, as on a line. A reference
    another of your trunks, lines or services holds is a 422, and no service
    is ordered. So is one an open bundle holds for a trunk it will set up. A
    retry after a lost answer can find the service with `GET
    /teams-direct-routing?externalRef=`.

    An account that may not order Teams Direct Routing answers 403.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTeamsDirectRoutingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateTeamsDirectRoutingResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateTeamsDirectRoutingBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateTeamsDirectRoutingResponse201 | Error]:
    """ Order a Teams Direct Routing Service

     >**Required Scope(s):** voice:create

    Orders a Teams Direct Routing service: a name, a label and a channel
    limit. Its SIP settings are the ones Microsoft requires, so none are
    chosen here.

    The label is the first part of each of the service's domains, one per
    site, such as `contoso.qld.teams.checknetworks.tel`. It is 3 to 40
    lowercase letters, digits and hyphens, starting and ending with a letter
    or digit. A label any service has ever had, including a closed one, is a
    422: labels are never reused.

    **The service bills from now**: each channel of the limit monthly, and
    its calls as usage. Next, add each domain in `sites` to your Microsoft
    365 tenant and send the TXT value Microsoft gives for each with `PUT
    /teams-direct-routing/{label}/verification/{site}`.

    `externalRef` and `metadata` are yours to set, as on a line. A reference
    another of your trunks, lines or services holds is a 422, and no service
    is ordered. So is one an open bundle holds for a trunk it will set up. A
    retry after a lost answer can find the service with `GET
    /teams-direct-routing?externalRef=`.

    An account that may not order Teams Direct Routing answers 403.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTeamsDirectRoutingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateTeamsDirectRoutingResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateTeamsDirectRoutingBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateTeamsDirectRoutingResponse201 | Error | None:
    """ Order a Teams Direct Routing Service

     >**Required Scope(s):** voice:create

    Orders a Teams Direct Routing service: a name, a label and a channel
    limit. Its SIP settings are the ones Microsoft requires, so none are
    chosen here.

    The label is the first part of each of the service's domains, one per
    site, such as `contoso.qld.teams.checknetworks.tel`. It is 3 to 40
    lowercase letters, digits and hyphens, starting and ending with a letter
    or digit. A label any service has ever had, including a closed one, is a
    422: labels are never reused.

    **The service bills from now**: each channel of the limit monthly, and
    its calls as usage. Next, add each domain in `sites` to your Microsoft
    365 tenant and send the TXT value Microsoft gives for each with `PUT
    /teams-direct-routing/{label}/verification/{site}`.

    `externalRef` and `metadata` are yours to set, as on a line. A reference
    another of your trunks, lines or services holds is a 422, and no service
    is ordered. So is one an open bundle holds for a trunk it will set up. A
    retry after a lost answer can find the service with `GET
    /teams-direct-routing?externalRef=`.

    An account that may not order Teams Direct Routing answers 403.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateTeamsDirectRoutingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateTeamsDirectRoutingResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
