from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.managed_router_result import ManagedRouterResult
from ...models.patch_data_service_router_body import PatchDataServiceRouterBody
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ref: str,
    *,
    body: PatchDataServiceRouterBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/data/services/{ref}/router".format(ref=quote(str(ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ManagedRouterResult | None:
    if response.status_code == 200:
        response_200 = ManagedRouterResult.from_dict(response.json())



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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ManagedRouterResult]:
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
    body: PatchDataServiceRouterBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ManagedRouterResult]:
    """ Change a Managed Router's Wi-Fi

     Changes this service's Wi-Fi name, its password, or both. One you leave
    out stays as it is. The change reaches the router as a `settings` action,
    shown as `lastAction`. Before a router has reported, it is saved for when
    one does.

    A new name must start as your template for the model says
    (`wifiNamePrefix`). `409` with `managed_router_busy` means an earlier
    action is still waiting or running.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PatchDataServiceRouterBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ManagedRouterResult]
     """


    kwargs = _get_kwargs(
        ref=ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PatchDataServiceRouterBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | ManagedRouterResult | None:
    """ Change a Managed Router's Wi-Fi

     Changes this service's Wi-Fi name, its password, or both. One you leave
    out stays as it is. The change reaches the router as a `settings` action,
    shown as `lastAction`. Before a router has reported, it is saved for when
    one does.

    A new name must start as your template for the model says
    (`wifiNamePrefix`). `409` with `managed_router_busy` means an earlier
    action is still waiting or running.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PatchDataServiceRouterBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ManagedRouterResult
     """


    return sync_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PatchDataServiceRouterBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | ManagedRouterResult]:
    """ Change a Managed Router's Wi-Fi

     Changes this service's Wi-Fi name, its password, or both. One you leave
    out stays as it is. The change reaches the router as a `settings` action,
    shown as `lastAction`. Before a router has reported, it is saved for when
    one does.

    A new name must start as your template for the model says
    (`wifiNamePrefix`). `409` with `managed_router_busy` means an earlier
    action is still waiting or running.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PatchDataServiceRouterBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ManagedRouterResult]
     """


    kwargs = _get_kwargs(
        ref=ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,
    body: PatchDataServiceRouterBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | ManagedRouterResult | None:
    """ Change a Managed Router's Wi-Fi

     Changes this service's Wi-Fi name, its password, or both. One you leave
    out stays as it is. The change reaches the router as a `settings` action,
    shown as `lastAction`. Before a router has reported, it is saved for when
    one does.

    A new name must start as your template for the model says
    (`wifiNamePrefix`). `409` with `managed_router_busy` means an earlier
    action is still waiting or running.

    Args:
        ref (str):
        idempotency_key (str | Unset):
        body (PatchDataServiceRouterBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ManagedRouterResult
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
