from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_locations_program_type import check_get_locations_program_type
from ...models.get_locations_program_type import GetLocationsProgramType
from ...models.get_locations_response_200 import GetLocationsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,
    program_type: GetLocationsProgramType | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["localityName"] = locality_name

    params["postcode"] = postcode

    params["locId"] = loc_id

    json_program_type: str | Unset = UNSET
    if not isinstance(program_type, Unset):
        json_program_type = program_type

    params["programType"] = json_program_type


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/planning/fibre_uplift/locations",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetLocationsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetLocationsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetLocationsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,
    program_type: GetLocationsProgramType | Unset = UNSET,

) -> Response[Error | GetLocationsResponse200]:
    """ nbn™ Fibre Uplift Locations

     >**Required Scope(s):** data:read

    Query the nbn™ Rollout Status Report for planned or ready Fibre Uplift
    locations, filtered by locality, postcode or location reference.

    Args:
        locality_name (str | Unset):
        postcode (str | Unset):
        loc_id (str | Unset):
        program_type (GetLocationsProgramType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLocationsResponse200]
     """


    kwargs = _get_kwargs(
        locality_name=locality_name,
postcode=postcode,
loc_id=loc_id,
program_type=program_type,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,
    program_type: GetLocationsProgramType | Unset = UNSET,

) -> Error | GetLocationsResponse200 | None:
    """ nbn™ Fibre Uplift Locations

     >**Required Scope(s):** data:read

    Query the nbn™ Rollout Status Report for planned or ready Fibre Uplift
    locations, filtered by locality, postcode or location reference.

    Args:
        locality_name (str | Unset):
        postcode (str | Unset):
        loc_id (str | Unset):
        program_type (GetLocationsProgramType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLocationsResponse200
     """


    return sync_detailed(
        client=client,
locality_name=locality_name,
postcode=postcode,
loc_id=loc_id,
program_type=program_type,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,
    program_type: GetLocationsProgramType | Unset = UNSET,

) -> Response[Error | GetLocationsResponse200]:
    """ nbn™ Fibre Uplift Locations

     >**Required Scope(s):** data:read

    Query the nbn™ Rollout Status Report for planned or ready Fibre Uplift
    locations, filtered by locality, postcode or location reference.

    Args:
        locality_name (str | Unset):
        postcode (str | Unset):
        loc_id (str | Unset):
        program_type (GetLocationsProgramType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetLocationsResponse200]
     """


    kwargs = _get_kwargs(
        locality_name=locality_name,
postcode=postcode,
loc_id=loc_id,
program_type=program_type,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    locality_name: str | Unset = UNSET,
    postcode: str | Unset = UNSET,
    loc_id: str | Unset = UNSET,
    program_type: GetLocationsProgramType | Unset = UNSET,

) -> Error | GetLocationsResponse200 | None:
    """ nbn™ Fibre Uplift Locations

     >**Required Scope(s):** data:read

    Query the nbn™ Rollout Status Report for planned or ready Fibre Uplift
    locations, filtered by locality, postcode or location reference.

    Args:
        locality_name (str | Unset):
        postcode (str | Unset):
        loc_id (str | Unset):
        program_type (GetLocationsProgramType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetLocationsResponse200
     """


    return (await asyncio_detailed(
        client=client,
locality_name=locality_name,
postcode=postcode,
loc_id=loc_id,
program_type=program_type,

    )).parsed
