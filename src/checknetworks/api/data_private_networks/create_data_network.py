from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_data_network_body import CreateDataNetworkBody
from ...models.create_data_network_response_201 import CreateDataNetworkResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateDataNetworkBody,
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
        "url": "/data/networks",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateDataNetworkResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateDataNetworkResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateDataNetworkResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDataNetworkBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateDataNetworkResponse201 | Error]:
    """ Create a Private Network (Not available yet)

     >**Required Scope(s):** data:create

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Makes a two-site link or a many-site network, with no site yet. Add its
    sites with `POST /data/networks/{networkId}/sites`. There is no charge
    for a network, and no staff step: our network applies each change within
    a few minutes.

    - A **two-site link** (`twoSite`) joins exactly two sites.
    - A **many-site network** (`manySite`) joins up to 50.
    - A **routed network** (`routed`, not available yet) joins up to 50,
      each site in its own private subnet, routed between them and nothing
      else. Its internet breakout is off until you switch it on with
      `PATCH /data/networks/{networkId}`.

    Name an `endUser` to make the network theirs: it then takes only that
    end user's services (or your own), and the end user sees it on their
    portal. Sends `privateNetwork.created`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateDataNetworkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateDataNetworkResponse201 | Error]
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
    body: CreateDataNetworkBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateDataNetworkResponse201 | Error | None:
    """ Create a Private Network (Not available yet)

     >**Required Scope(s):** data:create

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Makes a two-site link or a many-site network, with no site yet. Add its
    sites with `POST /data/networks/{networkId}/sites`. There is no charge
    for a network, and no staff step: our network applies each change within
    a few minutes.

    - A **two-site link** (`twoSite`) joins exactly two sites.
    - A **many-site network** (`manySite`) joins up to 50.
    - A **routed network** (`routed`, not available yet) joins up to 50,
      each site in its own private subnet, routed between them and nothing
      else. Its internet breakout is off until you switch it on with
      `PATCH /data/networks/{networkId}`.

    Name an `endUser` to make the network theirs: it then takes only that
    end user's services (or your own), and the end user sees it on their
    portal. Sends `privateNetwork.created`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateDataNetworkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateDataNetworkResponse201 | Error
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
    body: CreateDataNetworkBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateDataNetworkResponse201 | Error]:
    """ Create a Private Network (Not available yet)

     >**Required Scope(s):** data:create

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Makes a two-site link or a many-site network, with no site yet. Add its
    sites with `POST /data/networks/{networkId}/sites`. There is no charge
    for a network, and no staff step: our network applies each change within
    a few minutes.

    - A **two-site link** (`twoSite`) joins exactly two sites.
    - A **many-site network** (`manySite`) joins up to 50.
    - A **routed network** (`routed`, not available yet) joins up to 50,
      each site in its own private subnet, routed between them and nothing
      else. Its internet breakout is off until you switch it on with
      `PATCH /data/networks/{networkId}`.

    Name an `endUser` to make the network theirs: it then takes only that
    end user's services (or your own), and the end user sees it on their
    portal. Sends `privateNetwork.created`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateDataNetworkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateDataNetworkResponse201 | Error]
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
    body: CreateDataNetworkBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateDataNetworkResponse201 | Error | None:
    """ Create a Private Network (Not available yet)

     >**Required Scope(s):** data:create

    **Not available yet.** Private networks are not on sale yet; until
    they are, this answers `404`.

    Makes a two-site link or a many-site network, with no site yet. Add its
    sites with `POST /data/networks/{networkId}/sites`. There is no charge
    for a network, and no staff step: our network applies each change within
    a few minutes.

    - A **two-site link** (`twoSite`) joins exactly two sites.
    - A **many-site network** (`manySite`) joins up to 50.
    - A **routed network** (`routed`, not available yet) joins up to 50,
      each site in its own private subnet, routed between them and nothing
      else. Its internet breakout is off until you switch it on with
      `PATCH /data/networks/{networkId}`.

    Name an `endUser` to make the network theirs: it then takes only that
    end user's services (or your own), and the end user sees it on their
    portal. Sends `privateNetwork.created`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateDataNetworkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateDataNetworkResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
