from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_search_response_200_item import GetSearchResponse200Item
from ...models.get_search_state_territory_code import check_get_search_state_territory_code
from ...models.get_search_state_territory_code import GetSearchStateTerritoryCode
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    secondary_complex_name: str | Unset = UNSET,
    unit_type_code: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    level_number: str | Unset = UNSET,
    complex_road_number_1: str | Unset = UNSET,
    complex_road_number_2: str | Unset = UNSET,
    complex_road_name: str | Unset = UNSET,
    complex_road_type_code: str | Unset = UNSET,
    complex_road_suffix_code: str | Unset = UNSET,
    address_site_name: str | Unset = UNSET,
    lot_number: str | Unset = UNSET,
    plan_number: str | Unset = UNSET,
    road_number_1: str | Unset = UNSET,
    road_number_2: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    road_suffix_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    state_territory_code: GetSearchStateTerritoryCode | Unset = UNSET,
    gnaf: str | Unset = UNSET,
    latitude: float | Unset = UNSET,
    longitude: float | Unset = UNSET,
    full_text: str | Unset = UNSET,
    adjust_full_text: bool | Unset = UNSET,
    requery_full_text: bool | Unset = UNSET,
    rank_results: bool | Unset = UNSET,
    fuzzy: bool | Unset = UNSET,
    limit: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["secondaryComplexName"] = secondary_complex_name

    params["unitTypeCode"] = unit_type_code

    params["unitNumber"] = unit_number

    params["levelNumber"] = level_number

    params["complexRoadNumber1"] = complex_road_number_1

    params["complexRoadNumber2"] = complex_road_number_2

    params["complexRoadName"] = complex_road_name

    params["complexRoadTypeCode"] = complex_road_type_code

    params["complexRoadSuffixCode"] = complex_road_suffix_code

    params["addressSiteName"] = address_site_name

    params["lotNumber"] = lot_number

    params["planNumber"] = plan_number

    params["roadNumber1"] = road_number_1

    params["roadNumber2"] = road_number_2

    params["roadName"] = road_name

    params["roadTypeCode"] = road_type_code

    params["roadSuffixCode"] = road_suffix_code

    params["localityName"] = locality_name

    params["postcode"] = postcode

    json_state_territory_code: str | Unset = UNSET
    if not isinstance(state_territory_code, Unset):
        json_state_territory_code = state_territory_code

    params["stateTerritoryCode"] = json_state_territory_code

    params["gnaf"] = gnaf

    params["latitude"] = latitude

    params["longitude"] = longitude

    params["fullText"] = full_text

    params["adjustFullText"] = adjust_full_text

    params["requeryFullText"] = requery_full_text

    params["rankResults"] = rank_results

    params["fuzzy"] = fuzzy

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/address/search",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | list[GetSearchResponse200Item] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = GetSearchResponse200Item.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | list[GetSearchResponse200Item]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    secondary_complex_name: str | Unset = UNSET,
    unit_type_code: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    level_number: str | Unset = UNSET,
    complex_road_number_1: str | Unset = UNSET,
    complex_road_number_2: str | Unset = UNSET,
    complex_road_name: str | Unset = UNSET,
    complex_road_type_code: str | Unset = UNSET,
    complex_road_suffix_code: str | Unset = UNSET,
    address_site_name: str | Unset = UNSET,
    lot_number: str | Unset = UNSET,
    plan_number: str | Unset = UNSET,
    road_number_1: str | Unset = UNSET,
    road_number_2: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    road_suffix_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    state_territory_code: GetSearchStateTerritoryCode | Unset = UNSET,
    gnaf: str | Unset = UNSET,
    latitude: float | Unset = UNSET,
    longitude: float | Unset = UNSET,
    full_text: str | Unset = UNSET,
    adjust_full_text: bool | Unset = UNSET,
    requery_full_text: bool | Unset = UNSET,
    rank_results: bool | Unset = UNSET,
    fuzzy: bool | Unset = UNSET,
    limit: int | Unset = 50,

) -> Response[Error | list[GetSearchResponse200Item]]:
    """ Request the nbn™ Location ID (LOC #) for an address

     >**Required Scope(s):** data:read

    Finds the nbn Location ID (LOC #) for an address. It also returns the
    official address details. The answer is a bare array of addresses, without
    a `results` wrapper, in nbn's own shape.

    Send at least one of these:

    - A `gnaf` ID.
    - A `fullText` address string.
    - `latitude` and `longitude` coordinates.
    - Physical address fields, with `postcode` or `stateTerritoryCode`.

    A parameter combination we do not support returns `400 Bad Request` with
    the reason.

    Args:
        secondary_complex_name (str | Unset):
        unit_type_code (str | Unset):
        unit_number (str | Unset):
        level_number (str | Unset):
        complex_road_number_1 (str | Unset):
        complex_road_number_2 (str | Unset):
        complex_road_name (str | Unset):
        complex_road_type_code (str | Unset):
        complex_road_suffix_code (str | Unset):
        address_site_name (str | Unset):
        lot_number (str | Unset):
        plan_number (str | Unset):
        road_number_1 (str | Unset):
        road_number_2 (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        road_suffix_code (str | Unset):
        locality_name (str | Unset):
        postcode (str | Unset):
        state_territory_code (GetSearchStateTerritoryCode | Unset):
        gnaf (str | Unset):
        latitude (float | Unset):
        longitude (float | Unset):
        full_text (str | Unset):
        adjust_full_text (bool | Unset):
        requery_full_text (bool | Unset):
        rank_results (bool | Unset):
        fuzzy (bool | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[GetSearchResponse200Item]]
     """


    kwargs = _get_kwargs(
        secondary_complex_name=secondary_complex_name,
unit_type_code=unit_type_code,
unit_number=unit_number,
level_number=level_number,
complex_road_number_1=complex_road_number_1,
complex_road_number_2=complex_road_number_2,
complex_road_name=complex_road_name,
complex_road_type_code=complex_road_type_code,
complex_road_suffix_code=complex_road_suffix_code,
address_site_name=address_site_name,
lot_number=lot_number,
plan_number=plan_number,
road_number_1=road_number_1,
road_number_2=road_number_2,
road_name=road_name,
road_type_code=road_type_code,
road_suffix_code=road_suffix_code,
locality_name=locality_name,
postcode=postcode,
state_territory_code=state_territory_code,
gnaf=gnaf,
latitude=latitude,
longitude=longitude,
full_text=full_text,
adjust_full_text=adjust_full_text,
requery_full_text=requery_full_text,
rank_results=rank_results,
fuzzy=fuzzy,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    secondary_complex_name: str | Unset = UNSET,
    unit_type_code: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    level_number: str | Unset = UNSET,
    complex_road_number_1: str | Unset = UNSET,
    complex_road_number_2: str | Unset = UNSET,
    complex_road_name: str | Unset = UNSET,
    complex_road_type_code: str | Unset = UNSET,
    complex_road_suffix_code: str | Unset = UNSET,
    address_site_name: str | Unset = UNSET,
    lot_number: str | Unset = UNSET,
    plan_number: str | Unset = UNSET,
    road_number_1: str | Unset = UNSET,
    road_number_2: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    road_suffix_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    state_territory_code: GetSearchStateTerritoryCode | Unset = UNSET,
    gnaf: str | Unset = UNSET,
    latitude: float | Unset = UNSET,
    longitude: float | Unset = UNSET,
    full_text: str | Unset = UNSET,
    adjust_full_text: bool | Unset = UNSET,
    requery_full_text: bool | Unset = UNSET,
    rank_results: bool | Unset = UNSET,
    fuzzy: bool | Unset = UNSET,
    limit: int | Unset = 50,

) -> Error | list[GetSearchResponse200Item] | None:
    """ Request the nbn™ Location ID (LOC #) for an address

     >**Required Scope(s):** data:read

    Finds the nbn Location ID (LOC #) for an address. It also returns the
    official address details. The answer is a bare array of addresses, without
    a `results` wrapper, in nbn's own shape.

    Send at least one of these:

    - A `gnaf` ID.
    - A `fullText` address string.
    - `latitude` and `longitude` coordinates.
    - Physical address fields, with `postcode` or `stateTerritoryCode`.

    A parameter combination we do not support returns `400 Bad Request` with
    the reason.

    Args:
        secondary_complex_name (str | Unset):
        unit_type_code (str | Unset):
        unit_number (str | Unset):
        level_number (str | Unset):
        complex_road_number_1 (str | Unset):
        complex_road_number_2 (str | Unset):
        complex_road_name (str | Unset):
        complex_road_type_code (str | Unset):
        complex_road_suffix_code (str | Unset):
        address_site_name (str | Unset):
        lot_number (str | Unset):
        plan_number (str | Unset):
        road_number_1 (str | Unset):
        road_number_2 (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        road_suffix_code (str | Unset):
        locality_name (str | Unset):
        postcode (str | Unset):
        state_territory_code (GetSearchStateTerritoryCode | Unset):
        gnaf (str | Unset):
        latitude (float | Unset):
        longitude (float | Unset):
        full_text (str | Unset):
        adjust_full_text (bool | Unset):
        requery_full_text (bool | Unset):
        rank_results (bool | Unset):
        fuzzy (bool | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[GetSearchResponse200Item]
     """


    return sync_detailed(
        client=client,
secondary_complex_name=secondary_complex_name,
unit_type_code=unit_type_code,
unit_number=unit_number,
level_number=level_number,
complex_road_number_1=complex_road_number_1,
complex_road_number_2=complex_road_number_2,
complex_road_name=complex_road_name,
complex_road_type_code=complex_road_type_code,
complex_road_suffix_code=complex_road_suffix_code,
address_site_name=address_site_name,
lot_number=lot_number,
plan_number=plan_number,
road_number_1=road_number_1,
road_number_2=road_number_2,
road_name=road_name,
road_type_code=road_type_code,
road_suffix_code=road_suffix_code,
locality_name=locality_name,
postcode=postcode,
state_territory_code=state_territory_code,
gnaf=gnaf,
latitude=latitude,
longitude=longitude,
full_text=full_text,
adjust_full_text=adjust_full_text,
requery_full_text=requery_full_text,
rank_results=rank_results,
fuzzy=fuzzy,
limit=limit,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    secondary_complex_name: str | Unset = UNSET,
    unit_type_code: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    level_number: str | Unset = UNSET,
    complex_road_number_1: str | Unset = UNSET,
    complex_road_number_2: str | Unset = UNSET,
    complex_road_name: str | Unset = UNSET,
    complex_road_type_code: str | Unset = UNSET,
    complex_road_suffix_code: str | Unset = UNSET,
    address_site_name: str | Unset = UNSET,
    lot_number: str | Unset = UNSET,
    plan_number: str | Unset = UNSET,
    road_number_1: str | Unset = UNSET,
    road_number_2: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    road_suffix_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    state_territory_code: GetSearchStateTerritoryCode | Unset = UNSET,
    gnaf: str | Unset = UNSET,
    latitude: float | Unset = UNSET,
    longitude: float | Unset = UNSET,
    full_text: str | Unset = UNSET,
    adjust_full_text: bool | Unset = UNSET,
    requery_full_text: bool | Unset = UNSET,
    rank_results: bool | Unset = UNSET,
    fuzzy: bool | Unset = UNSET,
    limit: int | Unset = 50,

) -> Response[Error | list[GetSearchResponse200Item]]:
    """ Request the nbn™ Location ID (LOC #) for an address

     >**Required Scope(s):** data:read

    Finds the nbn Location ID (LOC #) for an address. It also returns the
    official address details. The answer is a bare array of addresses, without
    a `results` wrapper, in nbn's own shape.

    Send at least one of these:

    - A `gnaf` ID.
    - A `fullText` address string.
    - `latitude` and `longitude` coordinates.
    - Physical address fields, with `postcode` or `stateTerritoryCode`.

    A parameter combination we do not support returns `400 Bad Request` with
    the reason.

    Args:
        secondary_complex_name (str | Unset):
        unit_type_code (str | Unset):
        unit_number (str | Unset):
        level_number (str | Unset):
        complex_road_number_1 (str | Unset):
        complex_road_number_2 (str | Unset):
        complex_road_name (str | Unset):
        complex_road_type_code (str | Unset):
        complex_road_suffix_code (str | Unset):
        address_site_name (str | Unset):
        lot_number (str | Unset):
        plan_number (str | Unset):
        road_number_1 (str | Unset):
        road_number_2 (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        road_suffix_code (str | Unset):
        locality_name (str | Unset):
        postcode (str | Unset):
        state_territory_code (GetSearchStateTerritoryCode | Unset):
        gnaf (str | Unset):
        latitude (float | Unset):
        longitude (float | Unset):
        full_text (str | Unset):
        adjust_full_text (bool | Unset):
        requery_full_text (bool | Unset):
        rank_results (bool | Unset):
        fuzzy (bool | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[GetSearchResponse200Item]]
     """


    kwargs = _get_kwargs(
        secondary_complex_name=secondary_complex_name,
unit_type_code=unit_type_code,
unit_number=unit_number,
level_number=level_number,
complex_road_number_1=complex_road_number_1,
complex_road_number_2=complex_road_number_2,
complex_road_name=complex_road_name,
complex_road_type_code=complex_road_type_code,
complex_road_suffix_code=complex_road_suffix_code,
address_site_name=address_site_name,
lot_number=lot_number,
plan_number=plan_number,
road_number_1=road_number_1,
road_number_2=road_number_2,
road_name=road_name,
road_type_code=road_type_code,
road_suffix_code=road_suffix_code,
locality_name=locality_name,
postcode=postcode,
state_territory_code=state_territory_code,
gnaf=gnaf,
latitude=latitude,
longitude=longitude,
full_text=full_text,
adjust_full_text=adjust_full_text,
requery_full_text=requery_full_text,
rank_results=rank_results,
fuzzy=fuzzy,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    secondary_complex_name: str | Unset = UNSET,
    unit_type_code: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    level_number: str | Unset = UNSET,
    complex_road_number_1: str | Unset = UNSET,
    complex_road_number_2: str | Unset = UNSET,
    complex_road_name: str | Unset = UNSET,
    complex_road_type_code: str | Unset = UNSET,
    complex_road_suffix_code: str | Unset = UNSET,
    address_site_name: str | Unset = UNSET,
    lot_number: str | Unset = UNSET,
    plan_number: str | Unset = UNSET,
    road_number_1: str | Unset = UNSET,
    road_number_2: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    road_suffix_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    state_territory_code: GetSearchStateTerritoryCode | Unset = UNSET,
    gnaf: str | Unset = UNSET,
    latitude: float | Unset = UNSET,
    longitude: float | Unset = UNSET,
    full_text: str | Unset = UNSET,
    adjust_full_text: bool | Unset = UNSET,
    requery_full_text: bool | Unset = UNSET,
    rank_results: bool | Unset = UNSET,
    fuzzy: bool | Unset = UNSET,
    limit: int | Unset = 50,

) -> Error | list[GetSearchResponse200Item] | None:
    """ Request the nbn™ Location ID (LOC #) for an address

     >**Required Scope(s):** data:read

    Finds the nbn Location ID (LOC #) for an address. It also returns the
    official address details. The answer is a bare array of addresses, without
    a `results` wrapper, in nbn's own shape.

    Send at least one of these:

    - A `gnaf` ID.
    - A `fullText` address string.
    - `latitude` and `longitude` coordinates.
    - Physical address fields, with `postcode` or `stateTerritoryCode`.

    A parameter combination we do not support returns `400 Bad Request` with
    the reason.

    Args:
        secondary_complex_name (str | Unset):
        unit_type_code (str | Unset):
        unit_number (str | Unset):
        level_number (str | Unset):
        complex_road_number_1 (str | Unset):
        complex_road_number_2 (str | Unset):
        complex_road_name (str | Unset):
        complex_road_type_code (str | Unset):
        complex_road_suffix_code (str | Unset):
        address_site_name (str | Unset):
        lot_number (str | Unset):
        plan_number (str | Unset):
        road_number_1 (str | Unset):
        road_number_2 (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        road_suffix_code (str | Unset):
        locality_name (str | Unset):
        postcode (str | Unset):
        state_territory_code (GetSearchStateTerritoryCode | Unset):
        gnaf (str | Unset):
        latitude (float | Unset):
        longitude (float | Unset):
        full_text (str | Unset):
        adjust_full_text (bool | Unset):
        requery_full_text (bool | Unset):
        rank_results (bool | Unset):
        fuzzy (bool | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[GetSearchResponse200Item]
     """


    return (await asyncio_detailed(
        client=client,
secondary_complex_name=secondary_complex_name,
unit_type_code=unit_type_code,
unit_number=unit_number,
level_number=level_number,
complex_road_number_1=complex_road_number_1,
complex_road_number_2=complex_road_number_2,
complex_road_name=complex_road_name,
complex_road_type_code=complex_road_type_code,
complex_road_suffix_code=complex_road_suffix_code,
address_site_name=address_site_name,
lot_number=lot_number,
plan_number=plan_number,
road_number_1=road_number_1,
road_number_2=road_number_2,
road_name=road_name,
road_type_code=road_type_code,
road_suffix_code=road_suffix_code,
locality_name=locality_name,
postcode=postcode,
state_territory_code=state_territory_code,
gnaf=gnaf,
latitude=latitude,
longitude=longitude,
full_text=full_text,
adjust_full_text=adjust_full_text,
requery_full_text=requery_full_text,
rank_results=rank_results,
fuzzy=fuzzy,
limit=limit,

    )).parsed
