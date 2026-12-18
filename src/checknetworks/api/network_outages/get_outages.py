from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_outages_sort import check_get_outages_sort
from ...models.get_outages_sort import GetOutagesSort
from ...models.get_outages_status_item import check_get_outages_status_item
from ...models.get_outages_status_item import GetOutagesStatusItem
from ...models.get_outages_type_item import check_get_outages_type_item
from ...models.get_outages_type_item import GetOutagesTypeItem
from ...models.network_outages import NetworkOutages
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: list[GetOutagesStatusItem] | Unset = UNSET,
    type_: list[GetOutagesTypeItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetOutagesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: list[str] | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = []
        for status_item_data in status:
            status_item: str = status_item_data
            json_status.append(status_item)


    params["status"] = json_status

    json_type_: list[str] | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = []
        for type_item_data in type_:
            type_item: str = type_item_data
            json_type_.append(type_item)


    params["type"] = json_type_

    params["page"] = page

    params["perPage"] = per_page

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    params["updatedSince"] = updated_since

    params["createdFrom"] = created_from

    params["createdTo"] = created_to

    params["endUser"] = end_user


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/outages",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | NetworkOutages | None:
    if response.status_code == 200:
        response_200 = NetworkOutages.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | NetworkOutages]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: list[GetOutagesStatusItem] | Unset = UNSET,
    type_: list[GetOutagesTypeItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetOutagesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Response[Error | NetworkOutages]:
    """ List Outages affecting your Services

     >**Required Scope(s):** account:read

    Check Networks outages affecting services on your account, as published
    on our outage register under the Telecommunications (Customer
    Communications for Outages) Industry Standard 2024. It also lists the
    planned maintenance windows you were sent notice of. Unplanned outages
    come first, newest first, then planned windows by start time. The list is
    paged like every list, with `total`, `page`, `perPage` and `results`.

    An outage is included when it covers the service address of at least one
    live service on your account. That includes services you have attributed
    to your own end users. It is the same matching that decides who we
    notify, so this endpoint never disagrees with the outage notifications
    we send you.

    Each unplanned outage names which of your services it hit
    (`yourAffectedServices`) and the end user each belongs to. You can tell
    your end users without matching addresses yourself.

    We return only published register entries.

    Every time is UTC, as everywhere in the API. `timezone` names the
    affected area's zone, so you can show the times locally.

    `q` searches the reference, title, affected suburbs and postcodes.

    This is different from the carrier outage endpoints (`/nbn/outage/...`,
    `/opticomm/outage/...`). They report a single carrier's view of a single
    carrier reference. Use this endpoint for what is affecting your
    services, and those for carrier-specific detail.

    The full public register, including outages that do not affect your
    services, is available without authentication at
    <https://status.checknetworks.tools>.

    Args:
        status (list[GetOutagesStatusItem] | Unset):
        type_ (list[GetOutagesTypeItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetOutagesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        end_user (str | Unset):  Example: 100042.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NetworkOutages]
     """


    kwargs = _get_kwargs(
        status=status,
type_=type_,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
end_user=end_user,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    status: list[GetOutagesStatusItem] | Unset = UNSET,
    type_: list[GetOutagesTypeItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetOutagesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Error | NetworkOutages | None:
    """ List Outages affecting your Services

     >**Required Scope(s):** account:read

    Check Networks outages affecting services on your account, as published
    on our outage register under the Telecommunications (Customer
    Communications for Outages) Industry Standard 2024. It also lists the
    planned maintenance windows you were sent notice of. Unplanned outages
    come first, newest first, then planned windows by start time. The list is
    paged like every list, with `total`, `page`, `perPage` and `results`.

    An outage is included when it covers the service address of at least one
    live service on your account. That includes services you have attributed
    to your own end users. It is the same matching that decides who we
    notify, so this endpoint never disagrees with the outage notifications
    we send you.

    Each unplanned outage names which of your services it hit
    (`yourAffectedServices`) and the end user each belongs to. You can tell
    your end users without matching addresses yourself.

    We return only published register entries.

    Every time is UTC, as everywhere in the API. `timezone` names the
    affected area's zone, so you can show the times locally.

    `q` searches the reference, title, affected suburbs and postcodes.

    This is different from the carrier outage endpoints (`/nbn/outage/...`,
    `/opticomm/outage/...`). They report a single carrier's view of a single
    carrier reference. Use this endpoint for what is affecting your
    services, and those for carrier-specific detail.

    The full public register, including outages that do not affect your
    services, is available without authentication at
    <https://status.checknetworks.tools>.

    Args:
        status (list[GetOutagesStatusItem] | Unset):
        type_ (list[GetOutagesTypeItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetOutagesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        end_user (str | Unset):  Example: 100042.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NetworkOutages
     """


    return sync_detailed(
        client=client,
status=status,
type_=type_,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
end_user=end_user,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: list[GetOutagesStatusItem] | Unset = UNSET,
    type_: list[GetOutagesTypeItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetOutagesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Response[Error | NetworkOutages]:
    """ List Outages affecting your Services

     >**Required Scope(s):** account:read

    Check Networks outages affecting services on your account, as published
    on our outage register under the Telecommunications (Customer
    Communications for Outages) Industry Standard 2024. It also lists the
    planned maintenance windows you were sent notice of. Unplanned outages
    come first, newest first, then planned windows by start time. The list is
    paged like every list, with `total`, `page`, `perPage` and `results`.

    An outage is included when it covers the service address of at least one
    live service on your account. That includes services you have attributed
    to your own end users. It is the same matching that decides who we
    notify, so this endpoint never disagrees with the outage notifications
    we send you.

    Each unplanned outage names which of your services it hit
    (`yourAffectedServices`) and the end user each belongs to. You can tell
    your end users without matching addresses yourself.

    We return only published register entries.

    Every time is UTC, as everywhere in the API. `timezone` names the
    affected area's zone, so you can show the times locally.

    `q` searches the reference, title, affected suburbs and postcodes.

    This is different from the carrier outage endpoints (`/nbn/outage/...`,
    `/opticomm/outage/...`). They report a single carrier's view of a single
    carrier reference. Use this endpoint for what is affecting your
    services, and those for carrier-specific detail.

    The full public register, including outages that do not affect your
    services, is available without authentication at
    <https://status.checknetworks.tools>.

    Args:
        status (list[GetOutagesStatusItem] | Unset):
        type_ (list[GetOutagesTypeItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetOutagesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        end_user (str | Unset):  Example: 100042.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NetworkOutages]
     """


    kwargs = _get_kwargs(
        status=status,
type_=type_,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
end_user=end_user,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    status: list[GetOutagesStatusItem] | Unset = UNSET,
    type_: list[GetOutagesTypeItem] | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,
    sort: GetOutagesSort | Unset = UNSET,
    q: str | Unset = UNSET,
    updated_since: str | Unset = UNSET,
    created_from: str | Unset = UNSET,
    created_to: str | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Error | NetworkOutages | None:
    """ List Outages affecting your Services

     >**Required Scope(s):** account:read

    Check Networks outages affecting services on your account, as published
    on our outage register under the Telecommunications (Customer
    Communications for Outages) Industry Standard 2024. It also lists the
    planned maintenance windows you were sent notice of. Unplanned outages
    come first, newest first, then planned windows by start time. The list is
    paged like every list, with `total`, `page`, `perPage` and `results`.

    An outage is included when it covers the service address of at least one
    live service on your account. That includes services you have attributed
    to your own end users. It is the same matching that decides who we
    notify, so this endpoint never disagrees with the outage notifications
    we send you.

    Each unplanned outage names which of your services it hit
    (`yourAffectedServices`) and the end user each belongs to. You can tell
    your end users without matching addresses yourself.

    We return only published register entries.

    Every time is UTC, as everywhere in the API. `timezone` names the
    affected area's zone, so you can show the times locally.

    `q` searches the reference, title, affected suburbs and postcodes.

    This is different from the carrier outage endpoints (`/nbn/outage/...`,
    `/opticomm/outage/...`). They report a single carrier's view of a single
    carrier reference. Use this endpoint for what is affecting your
    services, and those for carrier-specific detail.

    The full public register, including outages that do not affect your
    services, is available without authentication at
    <https://status.checknetworks.tools>.

    Args:
        status (list[GetOutagesStatusItem] | Unset):
        type_ (list[GetOutagesTypeItem] | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.
        sort (GetOutagesSort | Unset):
        q (str | Unset):
        updated_since (str | Unset):
        created_from (str | Unset):
        created_to (str | Unset):
        end_user (str | Unset):  Example: 100042.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NetworkOutages
     """


    return (await asyncio_detailed(
        client=client,
status=status,
type_=type_,
page=page,
per_page=per_page,
sort=sort,
q=q,
updated_since=updated_since,
created_from=created_from,
created_to=created_to,
end_user=end_user,

    )).parsed
