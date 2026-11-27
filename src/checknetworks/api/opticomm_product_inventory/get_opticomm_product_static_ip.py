from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_carrier_error import OpticommCarrierError
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    product_id: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/product/static_ip/{product_id}".format(product_id=quote(str(product_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | Error | OpticommCarrierError | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 400:
        def _parse_response_400(data: object) -> Error | OpticommCarrierError:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_400_type_0 = OpticommCarrierError.from_dict(data)



                return response_400_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_400_type_1 = Error.from_dict(data)



            return response_400_type_1

        response_400 = _parse_response_400(response.json())

        return response_400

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error | Error | OpticommCarrierError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error | Error | OpticommCarrierError]:
    """ Add or Remove Layer 3 Service Static IP

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Toggles the static-IP add-on on a Layer 3 service at the carrier. This
    is the carrier's own GET, which changes state, and we pass it on. It
    answers `200` with no body, as the carrier does. Once the carrier
    confirms, the applied policy shows on the service document at
    `/opticomm/product/{productId}`.

    It changes the service, so it is a write. A suspended account is
    refused with `403` `account_suspended`, as on any other write.

    Args:
        product_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Error | OpticommCarrierError]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    product_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | Error | OpticommCarrierError | None:
    """ Add or Remove Layer 3 Service Static IP

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Toggles the static-IP add-on on a Layer 3 service at the carrier. This
    is the carrier's own GET, which changes state, and we pass it on. It
    answers `200` with no body, as the carrier does. Once the carrier
    confirms, the applied policy shows on the service document at
    `/opticomm/product/{productId}`.

    It changes the service, so it is a write. A suspended account is
    refused with `403` `account_suspended`, as on any other write.

    Args:
        product_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Error | OpticommCarrierError
     """


    return sync_detailed(
        product_id=product_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | Error | Error | OpticommCarrierError]:
    """ Add or Remove Layer 3 Service Static IP

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Toggles the static-IP add-on on a Layer 3 service at the carrier. This
    is the carrier's own GET, which changes state, and we pass it on. It
    answers `200` with no body, as the carrier does. Once the carrier
    confirms, the applied policy shows on the service document at
    `/opticomm/product/{productId}`.

    It changes the service, so it is a write. A suspended account is
    refused with `403` `account_suspended`, as on any other write.

    Args:
        product_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Error | OpticommCarrierError]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    product_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | Error | Error | OpticommCarrierError | None:
    """ Add or Remove Layer 3 Service Static IP

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Toggles the static-IP add-on on a Layer 3 service at the carrier. This
    is the carrier's own GET, which changes state, and we pass it on. It
    answers `200` with no body, as the carrier does. Once the carrier
    confirms, the applied policy shows on the service document at
    `/opticomm/product/{productId}`.

    It changes the service, so it is a write. A suspended account is
    refused with `403` `account_suspended`, as on any other write.

    Args:
        product_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Error | OpticommCarrierError
     """


    return (await asyncio_detailed(
        product_id=product_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
