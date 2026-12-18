from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_expand_item import check_get_data_service_expand_item
from ...models.get_data_service_expand_item import GetDataServiceExpandItem
from ...models.get_data_service_response_200 import GetDataServiceResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    expand: list[GetDataServiceExpandItem] | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_expand: list[str] | Unset = UNSET
    if not isinstance(expand, Unset):
        json_expand = []
        for expand_item_data in expand:
            expand_item: str = expand_item_data
            json_expand.append(expand_item)


    params["expand"] = json_expand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/{ref}".format(ref=quote(str(ref), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    expand: list[GetDataServiceExpandItem] | Unset = UNSET,

) -> Response[Error | GetDataServiceResponse200]:
    """ Retrieve a Service

     Returns one of your data services, with its speed and whether it is
    connected right now.

    Address it by its product reference (`id`, an NBN PRI or an Opticomm
    product) or its service reference (`serviceId`, such as an AVC).

    We read the live status from our RADIUS. Some networks can only tell us by running
    a test. Then `session.status` is `OnRequest`. Ask
    GET /data/radius/{ref}/online with the service's `radiusUser`.

    `contract` is the term end and what disconnecting today would charge. It
    is null when there is no term.

    `suspension` says whether you can suspend or resume the service, why
    not when you cannot, and the suspension on it now.

    If a carrier reference was reused, the live service answers first. A
    suspended one comes next, then the newest.

    Args:
        ref (str):
        expand (list[GetDataServiceExpandItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
expand=expand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    expand: list[GetDataServiceExpandItem] | Unset = UNSET,

) -> Error | GetDataServiceResponse200 | None:
    """ Retrieve a Service

     Returns one of your data services, with its speed and whether it is
    connected right now.

    Address it by its product reference (`id`, an NBN PRI or an Opticomm
    product) or its service reference (`serviceId`, such as an AVC).

    We read the live status from our RADIUS. Some networks can only tell us by running
    a test. Then `session.status` is `OnRequest`. Ask
    GET /data/radius/{ref}/online with the service's `radiusUser`.

    `contract` is the term end and what disconnecting today would charge. It
    is null when there is no term.

    `suspension` says whether you can suspend or resume the service, why
    not when you cannot, and the suspension on it now.

    If a carrier reference was reused, the live service answers first. A
    suspended one comes next, then the newest.

    Args:
        ref (str):
        expand (list[GetDataServiceExpandItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,
expand=expand,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    expand: list[GetDataServiceExpandItem] | Unset = UNSET,

) -> Response[Error | GetDataServiceResponse200]:
    """ Retrieve a Service

     Returns one of your data services, with its speed and whether it is
    connected right now.

    Address it by its product reference (`id`, an NBN PRI or an Opticomm
    product) or its service reference (`serviceId`, such as an AVC).

    We read the live status from our RADIUS. Some networks can only tell us by running
    a test. Then `session.status` is `OnRequest`. Ask
    GET /data/radius/{ref}/online with the service's `radiusUser`.

    `contract` is the term end and what disconnecting today would charge. It
    is null when there is no term.

    `suspension` says whether you can suspend or resume the service, why
    not when you cannot, and the suspension on it now.

    If a carrier reference was reused, the live service answers first. A
    suspended one comes next, then the newest.

    Args:
        ref (str):
        expand (list[GetDataServiceExpandItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,
expand=expand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    expand: list[GetDataServiceExpandItem] | Unset = UNSET,

) -> Error | GetDataServiceResponse200 | None:
    """ Retrieve a Service

     Returns one of your data services, with its speed and whether it is
    connected right now.

    Address it by its product reference (`id`, an NBN PRI or an Opticomm
    product) or its service reference (`serviceId`, such as an AVC).

    We read the live status from our RADIUS. Some networks can only tell us by running
    a test. Then `session.status` is `OnRequest`. Ask
    GET /data/radius/{ref}/online with the service's `radiusUser`.

    `contract` is the term end and what disconnecting today would charge. It
    is null when there is no term.

    `suspension` says whether you can suspend or resume the service, why
    not when you cannot, and the suspension on it now.

    If a carrier reference was reused, the live service answers first. A
    suspended one comes next, then the newest.

    Args:
        ref (str):
        expand (list[GetDataServiceExpandItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
expand=expand,

    )).parsed
