from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_delayed_order_submit_response_200 import PatchDelayedOrderSubmitResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    delayed_order_ref: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/nbn/orders/delayed/{delayed_order_ref}/submit".format(delayed_order_ref=quote(str(delayed_order_ref), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchDelayedOrderSubmitResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchDelayedOrderSubmitResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchDelayedOrderSubmitResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    delayed_order_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchDelayedOrderSubmitResponse200]:
    """ Submit a Delayed Order now, ignoring the Submission Time

     Limit: 30 per minute for the account (carrier write).

    Submits the Delayed Order to nbn now, instead of waiting for its
    scheduled time. Submission is final. You cannot recall the order once it
    is sent to the carrier.

    Args:
        delayed_order_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchDelayedOrderSubmitResponse200]
     """


    kwargs = _get_kwargs(
        delayed_order_ref=delayed_order_ref,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    delayed_order_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchDelayedOrderSubmitResponse200 | None:
    """ Submit a Delayed Order now, ignoring the Submission Time

     Limit: 30 per minute for the account (carrier write).

    Submits the Delayed Order to nbn now, instead of waiting for its
    scheduled time. Submission is final. You cannot recall the order once it
    is sent to the carrier.

    Args:
        delayed_order_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchDelayedOrderSubmitResponse200
     """


    return sync_detailed(
        delayed_order_ref=delayed_order_ref,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    delayed_order_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchDelayedOrderSubmitResponse200]:
    """ Submit a Delayed Order now, ignoring the Submission Time

     Limit: 30 per minute for the account (carrier write).

    Submits the Delayed Order to nbn now, instead of waiting for its
    scheduled time. Submission is final. You cannot recall the order once it
    is sent to the carrier.

    Args:
        delayed_order_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchDelayedOrderSubmitResponse200]
     """


    kwargs = _get_kwargs(
        delayed_order_ref=delayed_order_ref,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    delayed_order_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchDelayedOrderSubmitResponse200 | None:
    """ Submit a Delayed Order now, ignoring the Submission Time

     Limit: 30 per minute for the account (carrier write).

    Submits the Delayed Order to nbn now, instead of waiting for its
    scheduled time. Submission is final. You cannot recall the order once it
    is sent to the carrier.

    Args:
        delayed_order_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchDelayedOrderSubmitResponse200
     """


    return (await asyncio_detailed(
        delayed_order_ref=delayed_order_ref,
client=client,
idempotency_key=idempotency_key,

    )).parsed
