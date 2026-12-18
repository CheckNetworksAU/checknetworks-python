from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_interconnect_tag_response_200 import GetDataInterconnectTagResponse200
from typing import cast
from uuid import UUID



def _get_kwargs(
    interconnect_id: UUID,
    tag: int,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/interconnects/{interconnect_id}/tags/{tag}".format(interconnect_id=quote(str(interconnect_id), safe=""),tag=quote(str(tag), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataInterconnectTagResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataInterconnectTagResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataInterconnectTagResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    interconnect_id: UUID,
    tag: int,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataInterconnectTagResponse200]:
    """ Check a Tag on an Interconnect

     >**Required Scope(s):** data:read

    Whether a tag can be used on one of your interconnects, before you name
    it as the `cTag` of a layer 2 order or give it to a private network site.

    It is refused when it is outside 2 to 4094, when it is a POI's tag on a
    per-POI port, or when a service or a private network site already holds
    it, and `heldBy` names which. A tag one of your pending orders has
    already chosen is available, with a warning naming that order: the
    service built first keeps the tag, and the other is refused when it is
    built.

    This is the same check `POST /data/provisioning/layer2` makes with a
    `cTag`, so the answer here is the answer you get there. It reserves
    nothing. The answer is always a 200 for a number; it is in the body.

    Args:
        interconnect_id (UUID):
        tag (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataInterconnectTagResponse200]
     """


    kwargs = _get_kwargs(
        interconnect_id=interconnect_id,
tag=tag,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    interconnect_id: UUID,
    tag: int,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataInterconnectTagResponse200 | None:
    """ Check a Tag on an Interconnect

     >**Required Scope(s):** data:read

    Whether a tag can be used on one of your interconnects, before you name
    it as the `cTag` of a layer 2 order or give it to a private network site.

    It is refused when it is outside 2 to 4094, when it is a POI's tag on a
    per-POI port, or when a service or a private network site already holds
    it, and `heldBy` names which. A tag one of your pending orders has
    already chosen is available, with a warning naming that order: the
    service built first keeps the tag, and the other is refused when it is
    built.

    This is the same check `POST /data/provisioning/layer2` makes with a
    `cTag`, so the answer here is the answer you get there. It reserves
    nothing. The answer is always a 200 for a number; it is in the body.

    Args:
        interconnect_id (UUID):
        tag (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataInterconnectTagResponse200
     """


    return sync_detailed(
        interconnect_id=interconnect_id,
tag=tag,
client=client,

    ).parsed

async def asyncio_detailed(
    interconnect_id: UUID,
    tag: int,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataInterconnectTagResponse200]:
    """ Check a Tag on an Interconnect

     >**Required Scope(s):** data:read

    Whether a tag can be used on one of your interconnects, before you name
    it as the `cTag` of a layer 2 order or give it to a private network site.

    It is refused when it is outside 2 to 4094, when it is a POI's tag on a
    per-POI port, or when a service or a private network site already holds
    it, and `heldBy` names which. A tag one of your pending orders has
    already chosen is available, with a warning naming that order: the
    service built first keeps the tag, and the other is refused when it is
    built.

    This is the same check `POST /data/provisioning/layer2` makes with a
    `cTag`, so the answer here is the answer you get there. It reserves
    nothing. The answer is always a 200 for a number; it is in the body.

    Args:
        interconnect_id (UUID):
        tag (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataInterconnectTagResponse200]
     """


    kwargs = _get_kwargs(
        interconnect_id=interconnect_id,
tag=tag,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    interconnect_id: UUID,
    tag: int,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataInterconnectTagResponse200 | None:
    """ Check a Tag on an Interconnect

     >**Required Scope(s):** data:read

    Whether a tag can be used on one of your interconnects, before you name
    it as the `cTag` of a layer 2 order or give it to a private network site.

    It is refused when it is outside 2 to 4094, when it is a POI's tag on a
    per-POI port, or when a service or a private network site already holds
    it, and `heldBy` names which. A tag one of your pending orders has
    already chosen is available, with a warning naming that order: the
    service built first keeps the tag, and the other is refused when it is
    built.

    This is the same check `POST /data/provisioning/layer2` makes with a
    `cTag`, so the answer here is the answer you get there. It reserves
    nothing. The answer is always a 200 for a number; it is in the body.

    Args:
        interconnect_id (UUID):
        tag (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataInterconnectTagResponse200
     """


    return (await asyncio_detailed(
        interconnect_id=interconnect_id,
tag=tag,
client=client,

    )).parsed
