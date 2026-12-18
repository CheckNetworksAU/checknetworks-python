from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_addresses_search_response_200 import GetAddressesSearchResponse200
from ...models.get_addresses_search_state_territory_code import check_get_addresses_search_state_territory_code
from ...models.get_addresses_search_state_territory_code import GetAddressesSearchStateTerritoryCode
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    q: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    level_number: str | Unset = UNSET,
    road_number: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    state_territory_code: GetAddressesSearchStateTerritoryCode | Unset = UNSET,
    postcode: str | Unset = UNSET,
    limit: int | Unset = 10,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["q"] = q

    params["unitNumber"] = unit_number

    params["levelNumber"] = level_number

    params["roadNumber"] = road_number

    params["roadName"] = road_name

    params["roadTypeCode"] = road_type_code

    params["localityName"] = locality_name

    json_state_territory_code: str | Unset = UNSET
    if not isinstance(state_territory_code, Unset):
        json_state_territory_code = state_territory_code

    params["stateTerritoryCode"] = json_state_territory_code

    params["postcode"] = postcode

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/addresses/search",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAddressesSearchResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAddressesSearchResponse200.from_dict(response.json())



        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAddressesSearchResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    level_number: str | Unset = UNSET,
    road_number: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    state_territory_code: GetAddressesSearchStateTerritoryCode | Unset = UNSET,
    postcode: str | Unset = UNSET,
    limit: int | Unset = 10,

) -> Response[Error | GetAddressesSearchResponse200]:
    """ Search Addresses

     >**Required Scope(s):** none; any valid token

    Finds Australian addresses in our copy of G-NAF, best match first. It
    does not call a carrier, so it is quick enough for type-ahead.

    Send some of the address in `q`, the structured parameters, or both. The
    unit, level and road parameters are matched with `q`. `localityName`,
    `stateTerritoryCode` and `postcode` must match exactly. You need `q` or
    at least one of the unit, level or road parameters.

    Each match carries its G-NAF id. Use it for the carrier step. For NBN,
    call `GET /nbn/address/search?gnaf=`. For Opticomm, use the match's
    `opticommOpcId`.

    Args:
        q (str | Unset):
        unit_number (str | Unset):
        level_number (str | Unset):
        road_number (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        locality_name (str | Unset):
        state_territory_code (GetAddressesSearchStateTerritoryCode | Unset):
        postcode (str | Unset):
        limit (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAddressesSearchResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
unit_number=unit_number,
level_number=level_number,
road_number=road_number,
road_name=road_name,
road_type_code=road_type_code,
locality_name=locality_name,
state_territory_code=state_territory_code,
postcode=postcode,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    level_number: str | Unset = UNSET,
    road_number: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    state_territory_code: GetAddressesSearchStateTerritoryCode | Unset = UNSET,
    postcode: str | Unset = UNSET,
    limit: int | Unset = 10,

) -> Error | GetAddressesSearchResponse200 | None:
    """ Search Addresses

     >**Required Scope(s):** none; any valid token

    Finds Australian addresses in our copy of G-NAF, best match first. It
    does not call a carrier, so it is quick enough for type-ahead.

    Send some of the address in `q`, the structured parameters, or both. The
    unit, level and road parameters are matched with `q`. `localityName`,
    `stateTerritoryCode` and `postcode` must match exactly. You need `q` or
    at least one of the unit, level or road parameters.

    Each match carries its G-NAF id. Use it for the carrier step. For NBN,
    call `GET /nbn/address/search?gnaf=`. For Opticomm, use the match's
    `opticommOpcId`.

    Args:
        q (str | Unset):
        unit_number (str | Unset):
        level_number (str | Unset):
        road_number (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        locality_name (str | Unset):
        state_territory_code (GetAddressesSearchStateTerritoryCode | Unset):
        postcode (str | Unset):
        limit (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAddressesSearchResponse200
     """


    return sync_detailed(
        client=client,
q=q,
unit_number=unit_number,
level_number=level_number,
road_number=road_number,
road_name=road_name,
road_type_code=road_type_code,
locality_name=locality_name,
state_territory_code=state_territory_code,
postcode=postcode,
limit=limit,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    level_number: str | Unset = UNSET,
    road_number: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    state_territory_code: GetAddressesSearchStateTerritoryCode | Unset = UNSET,
    postcode: str | Unset = UNSET,
    limit: int | Unset = 10,

) -> Response[Error | GetAddressesSearchResponse200]:
    """ Search Addresses

     >**Required Scope(s):** none; any valid token

    Finds Australian addresses in our copy of G-NAF, best match first. It
    does not call a carrier, so it is quick enough for type-ahead.

    Send some of the address in `q`, the structured parameters, or both. The
    unit, level and road parameters are matched with `q`. `localityName`,
    `stateTerritoryCode` and `postcode` must match exactly. You need `q` or
    at least one of the unit, level or road parameters.

    Each match carries its G-NAF id. Use it for the carrier step. For NBN,
    call `GET /nbn/address/search?gnaf=`. For Opticomm, use the match's
    `opticommOpcId`.

    Args:
        q (str | Unset):
        unit_number (str | Unset):
        level_number (str | Unset):
        road_number (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        locality_name (str | Unset):
        state_territory_code (GetAddressesSearchStateTerritoryCode | Unset):
        postcode (str | Unset):
        limit (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAddressesSearchResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
unit_number=unit_number,
level_number=level_number,
road_number=road_number,
road_name=road_name,
road_type_code=road_type_code,
locality_name=locality_name,
state_territory_code=state_territory_code,
postcode=postcode,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    level_number: str | Unset = UNSET,
    road_number: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    state_territory_code: GetAddressesSearchStateTerritoryCode | Unset = UNSET,
    postcode: str | Unset = UNSET,
    limit: int | Unset = 10,

) -> Error | GetAddressesSearchResponse200 | None:
    """ Search Addresses

     >**Required Scope(s):** none; any valid token

    Finds Australian addresses in our copy of G-NAF, best match first. It
    does not call a carrier, so it is quick enough for type-ahead.

    Send some of the address in `q`, the structured parameters, or both. The
    unit, level and road parameters are matched with `q`. `localityName`,
    `stateTerritoryCode` and `postcode` must match exactly. You need `q` or
    at least one of the unit, level or road parameters.

    Each match carries its G-NAF id. Use it for the carrier step. For NBN,
    call `GET /nbn/address/search?gnaf=`. For Opticomm, use the match's
    `opticommOpcId`.

    Args:
        q (str | Unset):
        unit_number (str | Unset):
        level_number (str | Unset):
        road_number (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        locality_name (str | Unset):
        state_territory_code (GetAddressesSearchStateTerritoryCode | Unset):
        postcode (str | Unset):
        limit (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAddressesSearchResponse200
     """


    return (await asyncio_detailed(
        client=client,
q=q,
unit_number=unit_number,
level_number=level_number,
road_number=road_number,
road_name=road_name,
road_type_code=road_type_code,
locality_name=locality_name,
state_territory_code=state_territory_code,
postcode=postcode,
limit=limit,

    )).parsed
