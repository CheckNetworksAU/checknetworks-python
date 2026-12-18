from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...types import File, FileTypes
from io import BytesIO
from typing import cast



def _get_kwargs(
    payment_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/payments/{payment_id}/receipt".format(payment_id=quote(str(payment_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | File | None:
    if response.status_code == 200:
        response_200 = File(
             payload = BytesIO(response.content)
        )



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    payment_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | File]:
    """ Get Payment Receipt

     >**Required Scope(s):** billing:read

    Returns our receipt for one payment as a PDF. It is the same receipt the
    portal's invoice page links to. It shows the amount, the date received,
    the method and reference, and the invoices the payment was applied to. A
    payment not yet applied to an invoice says it is held as credit. A
    reversed payment is marked reversed. Another account's payment answers
    `404`.

    Args:
        payment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
     """


    kwargs = _get_kwargs(
        payment_id=payment_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    payment_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | File | None:
    """ Get Payment Receipt

     >**Required Scope(s):** billing:read

    Returns our receipt for one payment as a PDF. It is the same receipt the
    portal's invoice page links to. It shows the amount, the date received,
    the method and reference, and the invoices the payment was applied to. A
    payment not yet applied to an invoice says it is held as credit. A
    reversed payment is marked reversed. Another account's payment answers
    `404`.

    Args:
        payment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
     """


    return sync_detailed(
        payment_id=payment_id,
client=client,

    ).parsed

async def asyncio_detailed(
    payment_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | File]:
    """ Get Payment Receipt

     >**Required Scope(s):** billing:read

    Returns our receipt for one payment as a PDF. It is the same receipt the
    portal's invoice page links to. It shows the amount, the date received,
    the method and reference, and the invoices the payment was applied to. A
    payment not yet applied to an invoice says it is held as credit. A
    reversed payment is marked reversed. Another account's payment answers
    `404`.

    Args:
        payment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
     """


    kwargs = _get_kwargs(
        payment_id=payment_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    payment_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | File | None:
    """ Get Payment Receipt

     >**Required Scope(s):** billing:read

    Returns our receipt for one payment as a PDF. It is the same receipt the
    portal's invoice page links to. It shows the amount, the date received,
    the method and reference, and the invoices the payment was applied to. A
    payment not yet applied to an invoice says it is held as credit. A
    reversed payment is marked reversed. Another account's payment answers
    `404`.

    Args:
        payment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
     """


    return (await asyncio_detailed(
        payment_id=payment_id,
client=client,

    )).parsed
