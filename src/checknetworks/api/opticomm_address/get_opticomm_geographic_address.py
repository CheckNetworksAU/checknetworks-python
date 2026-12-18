from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_geographic_address import OpticommGeographicAddress
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    lot_number: str | Unset = UNSET,
    road_number_1: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    state_territory_code: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    latitude: str | Unset = UNSET,
    longitude: str | Unset = UNSET,
    full_text: str | Unset = UNSET,
    limit: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["lotNumber"] = lot_number

    params["roadNumber1"] = road_number_1

    params["roadName"] = road_name

    params["roadTypeCode"] = road_type_code

    params["localityName"] = locality_name

    params["postcode"] = postcode

    params["stateTerritoryCode"] = state_territory_code

    params["unitNumber"] = unit_number

    params["latitude"] = latitude

    params["longitude"] = longitude

    params["fullText"] = full_text

    params["limit"] = limit


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/geographicAddress",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | list[OpticommGeographicAddress] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpticommGeographicAddress.from_dict(response_200_item_data)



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | list[OpticommGeographicAddress]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    lot_number: str | Unset = UNSET,
    road_number_1: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    state_territory_code: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    latitude: str | Unset = UNSET,
    longitude: str | Unset = UNSET,
    full_text: str | Unset = UNSET,
    limit: int | Unset = 50,

) -> Response[Error | list[OpticommGeographicAddress]]:
    """ Search Geographic Addresses

     >**Required Scope(s):** data:read

    Searches the Opticomm property dataset with the carrier's npis-address
    parameters. The answer is a bare array of the carrier's own
    `geographicAddress` documents. We serve it from our copy of the carrier
    feed, which we import daily. There is no call to the carrier, so you
    have no rate to worry about.

    Send at least one search parameter. The carrier offers an unbounded
    dataset read called `bulkDownload`, and this API does not expose it.
    For the truth on serviceability (service class and offered products),
    use the live single-site qualification read. The dataset's values can
    lag the carrier by up to a day.

    Args:
        lot_number (str | Unset):
        road_number_1 (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        locality_name (str | Unset):
        postcode (str | Unset):
        state_territory_code (str | Unset):
        unit_number (str | Unset):
        latitude (str | Unset):
        longitude (str | Unset):
        full_text (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommGeographicAddress]]
     """


    kwargs = _get_kwargs(
        lot_number=lot_number,
road_number_1=road_number_1,
road_name=road_name,
road_type_code=road_type_code,
locality_name=locality_name,
postcode=postcode,
state_territory_code=state_territory_code,
unit_number=unit_number,
latitude=latitude,
longitude=longitude,
full_text=full_text,
limit=limit,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    lot_number: str | Unset = UNSET,
    road_number_1: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    state_territory_code: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    latitude: str | Unset = UNSET,
    longitude: str | Unset = UNSET,
    full_text: str | Unset = UNSET,
    limit: int | Unset = 50,

) -> Error | list[OpticommGeographicAddress] | None:
    """ Search Geographic Addresses

     >**Required Scope(s):** data:read

    Searches the Opticomm property dataset with the carrier's npis-address
    parameters. The answer is a bare array of the carrier's own
    `geographicAddress` documents. We serve it from our copy of the carrier
    feed, which we import daily. There is no call to the carrier, so you
    have no rate to worry about.

    Send at least one search parameter. The carrier offers an unbounded
    dataset read called `bulkDownload`, and this API does not expose it.
    For the truth on serviceability (service class and offered products),
    use the live single-site qualification read. The dataset's values can
    lag the carrier by up to a day.

    Args:
        lot_number (str | Unset):
        road_number_1 (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        locality_name (str | Unset):
        postcode (str | Unset):
        state_territory_code (str | Unset):
        unit_number (str | Unset):
        latitude (str | Unset):
        longitude (str | Unset):
        full_text (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommGeographicAddress]
     """


    return sync_detailed(
        client=client,
lot_number=lot_number,
road_number_1=road_number_1,
road_name=road_name,
road_type_code=road_type_code,
locality_name=locality_name,
postcode=postcode,
state_territory_code=state_territory_code,
unit_number=unit_number,
latitude=latitude,
longitude=longitude,
full_text=full_text,
limit=limit,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    lot_number: str | Unset = UNSET,
    road_number_1: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    state_territory_code: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    latitude: str | Unset = UNSET,
    longitude: str | Unset = UNSET,
    full_text: str | Unset = UNSET,
    limit: int | Unset = 50,

) -> Response[Error | list[OpticommGeographicAddress]]:
    """ Search Geographic Addresses

     >**Required Scope(s):** data:read

    Searches the Opticomm property dataset with the carrier's npis-address
    parameters. The answer is a bare array of the carrier's own
    `geographicAddress` documents. We serve it from our copy of the carrier
    feed, which we import daily. There is no call to the carrier, so you
    have no rate to worry about.

    Send at least one search parameter. The carrier offers an unbounded
    dataset read called `bulkDownload`, and this API does not expose it.
    For the truth on serviceability (service class and offered products),
    use the live single-site qualification read. The dataset's values can
    lag the carrier by up to a day.

    Args:
        lot_number (str | Unset):
        road_number_1 (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        locality_name (str | Unset):
        postcode (str | Unset):
        state_territory_code (str | Unset):
        unit_number (str | Unset):
        latitude (str | Unset):
        longitude (str | Unset):
        full_text (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommGeographicAddress]]
     """


    kwargs = _get_kwargs(
        lot_number=lot_number,
road_number_1=road_number_1,
road_name=road_name,
road_type_code=road_type_code,
locality_name=locality_name,
postcode=postcode,
state_territory_code=state_territory_code,
unit_number=unit_number,
latitude=latitude,
longitude=longitude,
full_text=full_text,
limit=limit,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    lot_number: str | Unset = UNSET,
    road_number_1: str | Unset = UNSET,
    road_name: str | Unset = UNSET,
    road_type_code: str | Unset = UNSET,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    state_territory_code: str | Unset = UNSET,
    unit_number: str | Unset = UNSET,
    latitude: str | Unset = UNSET,
    longitude: str | Unset = UNSET,
    full_text: str | Unset = UNSET,
    limit: int | Unset = 50,

) -> Error | list[OpticommGeographicAddress] | None:
    """ Search Geographic Addresses

     >**Required Scope(s):** data:read

    Searches the Opticomm property dataset with the carrier's npis-address
    parameters. The answer is a bare array of the carrier's own
    `geographicAddress` documents. We serve it from our copy of the carrier
    feed, which we import daily. There is no call to the carrier, so you
    have no rate to worry about.

    Send at least one search parameter. The carrier offers an unbounded
    dataset read called `bulkDownload`, and this API does not expose it.
    For the truth on serviceability (service class and offered products),
    use the live single-site qualification read. The dataset's values can
    lag the carrier by up to a day.

    Args:
        lot_number (str | Unset):
        road_number_1 (str | Unset):
        road_name (str | Unset):
        road_type_code (str | Unset):
        locality_name (str | Unset):
        postcode (str | Unset):
        state_territory_code (str | Unset):
        unit_number (str | Unset):
        latitude (str | Unset):
        longitude (str | Unset):
        full_text (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommGeographicAddress]
     """


    return (await asyncio_detailed(
        client=client,
lot_number=lot_number,
road_number_1=road_number_1,
road_name=road_name,
road_type_code=road_type_code,
locality_name=locality_name,
postcode=postcode,
state_territory_code=state_territory_code,
unit_number=unit_number,
latitude=latitude,
longitude=longitude,
full_text=full_text,
limit=limit,

    )).parsed
