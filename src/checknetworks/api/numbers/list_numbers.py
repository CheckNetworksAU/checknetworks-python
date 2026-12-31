from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_numbers_assigned import check_list_numbers_assigned
from ...models.list_numbers_assigned import ListNumbersAssigned
from ...models.list_numbers_format import check_list_numbers_format
from ...models.list_numbers_format import ListNumbersFormat
from ...models.list_numbers_has_emergency_address import check_list_numbers_has_emergency_address
from ...models.list_numbers_has_emergency_address import ListNumbersHasEmergencyAddress
from ...models.list_numbers_needs_attention import check_list_numbers_needs_attention
from ...models.list_numbers_needs_attention import ListNumbersNeedsAttention
from ...models.list_numbers_response_200 import ListNumbersResponse200
from ...models.list_numbers_route_type import check_list_numbers_route_type
from ...models.list_numbers_route_type import ListNumbersRouteType
from ...models.list_numbers_sort import check_list_numbers_sort
from ...models.list_numbers_sort import ListNumbersSort
from ...models.list_numbers_status import check_list_numbers_status
from ...models.list_numbers_status import ListNumbersStatus
from ...models.list_numbers_type import check_list_numbers_type
from ...models.list_numbers_type import ListNumbersType
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    type_: ListNumbersType | Unset = UNSET,
    szu: str | Unset = UNSET,
    status: ListNumbersStatus | Unset = UNSET,
    trunk: str | Unset = UNSET,
    route_type: ListNumbersRouteType | Unset = UNSET,
    assigned: ListNumbersAssigned | Unset = UNSET,
    has_emergency_address: ListNumbersHasEmergencyAddress | Unset = UNSET,
    format_: ListNumbersFormat | Unset = UNSET,
    end_user: str | Unset = UNSET,
    needs_attention: ListNumbersNeedsAttention | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListNumbersSort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["q"] = q

    params["externalRef"] = external_ref

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_

    params["type"] = json_type_

    params["szu"] = szu

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["trunk"] = trunk

    json_route_type: str | Unset = UNSET
    if not isinstance(route_type, Unset):
        json_route_type = route_type

    params["routeType"] = json_route_type

    json_assigned: str | Unset = UNSET
    if not isinstance(assigned, Unset):
        json_assigned = assigned

    params["assigned"] = json_assigned

    json_has_emergency_address: str | Unset = UNSET
    if not isinstance(has_emergency_address, Unset):
        json_has_emergency_address = has_emergency_address

    params["hasEmergencyAddress"] = json_has_emergency_address

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    params["endUser"] = end_user

    json_needs_attention: str | Unset = UNSET
    if not isinstance(needs_attention, Unset):
        json_needs_attention = needs_attention

    params["needsAttention"] = json_needs_attention

    params["page"] = page

    params["perPage"] = per_page

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/numbers",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListNumbersResponse200 | None:
    if response.status_code == 200:
        response_200 = ListNumbersResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListNumbersResponse200]:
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
    external_ref: str | Unset = UNSET,
    type_: ListNumbersType | Unset = UNSET,
    szu: str | Unset = UNSET,
    status: ListNumbersStatus | Unset = UNSET,
    trunk: str | Unset = UNSET,
    route_type: ListNumbersRouteType | Unset = UNSET,
    assigned: ListNumbersAssigned | Unset = UNSET,
    has_emergency_address: ListNumbersHasEmergencyAddress | Unset = UNSET,
    format_: ListNumbersFormat | Unset = UNSET,
    end_user: str | Unset = UNSET,
    needs_attention: ListNumbersNeedsAttention | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListNumbersSort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListNumbersResponse200]:
    """ List Phone Numbers

     >**Required Scope(s):** voice:read

    Returns a paginated list of all DID (Direct Inward Dialing) phone numbers assigned to your account,
    in number order. The filters below narrow the list and combine. They match the same numbers as the
    portal's Numbers page. Filter by `endUser` for the numbers one end user holds.

    For the whole list, set `format=csv` or `format=ndjson`. The response streams **every** match and
    ignores `page` and `perPage`. `csv` returns `text/csv`. It has a header row, then one row per number
    with the columns of a `results[]` item, and `routing` and `ipnd` as JSON. `ndjson` returns
    `application/x-ndjson`, with one `results[]` item per line.

    Args:
        q (str | Unset):  Example: 0755512.
        external_ref (str | Unset):
        type_ (ListNumbersType | Unset):
        szu (str | Unset):  Example: Brisbane.
        status (ListNumbersStatus | Unset):
        trunk (str | Unset):
        route_type (ListNumbersRouteType | Unset):
        assigned (ListNumbersAssigned | Unset):
        has_emergency_address (ListNumbersHasEmergencyAddress | Unset):
        format_ (ListNumbersFormat | Unset):
        end_user (str | Unset):  Example: 100042.
        needs_attention (ListNumbersNeedsAttention | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListNumbersSort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListNumbersResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
external_ref=external_ref,
type_=type_,
szu=szu,
status=status,
trunk=trunk,
route_type=route_type,
assigned=assigned,
has_emergency_address=has_emergency_address,
format_=format_,
end_user=end_user,
needs_attention=needs_attention,
page=page,
per_page=per_page,
sort=sort,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    type_: ListNumbersType | Unset = UNSET,
    szu: str | Unset = UNSET,
    status: ListNumbersStatus | Unset = UNSET,
    trunk: str | Unset = UNSET,
    route_type: ListNumbersRouteType | Unset = UNSET,
    assigned: ListNumbersAssigned | Unset = UNSET,
    has_emergency_address: ListNumbersHasEmergencyAddress | Unset = UNSET,
    format_: ListNumbersFormat | Unset = UNSET,
    end_user: str | Unset = UNSET,
    needs_attention: ListNumbersNeedsAttention | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListNumbersSort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListNumbersResponse200 | None:
    """ List Phone Numbers

     >**Required Scope(s):** voice:read

    Returns a paginated list of all DID (Direct Inward Dialing) phone numbers assigned to your account,
    in number order. The filters below narrow the list and combine. They match the same numbers as the
    portal's Numbers page. Filter by `endUser` for the numbers one end user holds.

    For the whole list, set `format=csv` or `format=ndjson`. The response streams **every** match and
    ignores `page` and `perPage`. `csv` returns `text/csv`. It has a header row, then one row per number
    with the columns of a `results[]` item, and `routing` and `ipnd` as JSON. `ndjson` returns
    `application/x-ndjson`, with one `results[]` item per line.

    Args:
        q (str | Unset):  Example: 0755512.
        external_ref (str | Unset):
        type_ (ListNumbersType | Unset):
        szu (str | Unset):  Example: Brisbane.
        status (ListNumbersStatus | Unset):
        trunk (str | Unset):
        route_type (ListNumbersRouteType | Unset):
        assigned (ListNumbersAssigned | Unset):
        has_emergency_address (ListNumbersHasEmergencyAddress | Unset):
        format_ (ListNumbersFormat | Unset):
        end_user (str | Unset):  Example: 100042.
        needs_attention (ListNumbersNeedsAttention | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListNumbersSort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListNumbersResponse200
     """


    return sync_detailed(
        client=client,
q=q,
external_ref=external_ref,
type_=type_,
szu=szu,
status=status,
trunk=trunk,
route_type=route_type,
assigned=assigned,
has_emergency_address=has_emergency_address,
format_=format_,
end_user=end_user,
needs_attention=needs_attention,
page=page,
per_page=per_page,
sort=sort,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    type_: ListNumbersType | Unset = UNSET,
    szu: str | Unset = UNSET,
    status: ListNumbersStatus | Unset = UNSET,
    trunk: str | Unset = UNSET,
    route_type: ListNumbersRouteType | Unset = UNSET,
    assigned: ListNumbersAssigned | Unset = UNSET,
    has_emergency_address: ListNumbersHasEmergencyAddress | Unset = UNSET,
    format_: ListNumbersFormat | Unset = UNSET,
    end_user: str | Unset = UNSET,
    needs_attention: ListNumbersNeedsAttention | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListNumbersSort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListNumbersResponse200]:
    """ List Phone Numbers

     >**Required Scope(s):** voice:read

    Returns a paginated list of all DID (Direct Inward Dialing) phone numbers assigned to your account,
    in number order. The filters below narrow the list and combine. They match the same numbers as the
    portal's Numbers page. Filter by `endUser` for the numbers one end user holds.

    For the whole list, set `format=csv` or `format=ndjson`. The response streams **every** match and
    ignores `page` and `perPage`. `csv` returns `text/csv`. It has a header row, then one row per number
    with the columns of a `results[]` item, and `routing` and `ipnd` as JSON. `ndjson` returns
    `application/x-ndjson`, with one `results[]` item per line.

    Args:
        q (str | Unset):  Example: 0755512.
        external_ref (str | Unset):
        type_ (ListNumbersType | Unset):
        szu (str | Unset):  Example: Brisbane.
        status (ListNumbersStatus | Unset):
        trunk (str | Unset):
        route_type (ListNumbersRouteType | Unset):
        assigned (ListNumbersAssigned | Unset):
        has_emergency_address (ListNumbersHasEmergencyAddress | Unset):
        format_ (ListNumbersFormat | Unset):
        end_user (str | Unset):  Example: 100042.
        needs_attention (ListNumbersNeedsAttention | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListNumbersSort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListNumbersResponse200]
     """


    kwargs = _get_kwargs(
        q=q,
external_ref=external_ref,
type_=type_,
szu=szu,
status=status,
trunk=trunk,
route_type=route_type,
assigned=assigned,
has_emergency_address=has_emergency_address,
format_=format_,
end_user=end_user,
needs_attention=needs_attention,
page=page,
per_page=per_page,
sort=sort,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    type_: ListNumbersType | Unset = UNSET,
    szu: str | Unset = UNSET,
    status: ListNumbersStatus | Unset = UNSET,
    trunk: str | Unset = UNSET,
    route_type: ListNumbersRouteType | Unset = UNSET,
    assigned: ListNumbersAssigned | Unset = UNSET,
    has_emergency_address: ListNumbersHasEmergencyAddress | Unset = UNSET,
    format_: ListNumbersFormat | Unset = UNSET,
    end_user: str | Unset = UNSET,
    needs_attention: ListNumbersNeedsAttention | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: ListNumbersSort | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListNumbersResponse200 | None:
    """ List Phone Numbers

     >**Required Scope(s):** voice:read

    Returns a paginated list of all DID (Direct Inward Dialing) phone numbers assigned to your account,
    in number order. The filters below narrow the list and combine. They match the same numbers as the
    portal's Numbers page. Filter by `endUser` for the numbers one end user holds.

    For the whole list, set `format=csv` or `format=ndjson`. The response streams **every** match and
    ignores `page` and `perPage`. `csv` returns `text/csv`. It has a header row, then one row per number
    with the columns of a `results[]` item, and `routing` and `ipnd` as JSON. `ndjson` returns
    `application/x-ndjson`, with one `results[]` item per line.

    Args:
        q (str | Unset):  Example: 0755512.
        external_ref (str | Unset):
        type_ (ListNumbersType | Unset):
        szu (str | Unset):  Example: Brisbane.
        status (ListNumbersStatus | Unset):
        trunk (str | Unset):
        route_type (ListNumbersRouteType | Unset):
        assigned (ListNumbersAssigned | Unset):
        has_emergency_address (ListNumbersHasEmergencyAddress | Unset):
        format_ (ListNumbersFormat | Unset):
        end_user (str | Unset):  Example: 100042.
        needs_attention (ListNumbersNeedsAttention | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (ListNumbersSort | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListNumbersResponse200
     """


    return (await asyncio_detailed(
        client=client,
q=q,
external_ref=external_ref,
type_=type_,
szu=szu,
status=status,
trunk=trunk,
route_type=route_type,
assigned=assigned,
has_emergency_address=has_emergency_address,
format_=format_,
end_user=end_user,
needs_attention=needs_attention,
page=page,
per_page=per_page,
sort=sort,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
brand=brand,

    )).parsed
