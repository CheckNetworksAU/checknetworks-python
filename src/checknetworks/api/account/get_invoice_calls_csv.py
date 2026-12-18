from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from typing import cast



def _get_kwargs(
    invoice_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/invoices/{invoice_id}/calls.csv".format(invoice_id=quote(str(invoice_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | str | None:
    if response.status_code == 200:
        response_200 = response.text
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | str]:
    """ Download Invoice Calls CSV

     >**Required Scope(s):** billing:read

    Downloads every call a Detailed invoice charges, as CSV. The invoice's
    PDF lists up to 5,000 calls; this file lists them all. It is the same file
    the portal offers and the invoice email attaches when it is under 10 MB.

    One row per call, after a header row:

    | Column | Holds |
    |---|---|
    | `Date / Time` | When the call started, on the invoice's clock (`YYYY-MM-DD HH:MM:SS`). |
    | `Time Zone` | That clock, as an IANA zone. |
    | `Number Dialled` | The number called. |
    | `Duration (seconds)` | The call's length. |
    | `Call Class` | The class the call is billed under, as the invoice names it. |
    | `Charge (excl. GST)` | The call's charge in dollars, to $0.0001. |
    | `Included` | `Yes` when a plan included the call, which then charges `0.0000`. |

    A Summary invoice, an invoice with no calls, a draft, or an invoice
    outside your account returns `404`.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | str | None:
    """ Download Invoice Calls CSV

     >**Required Scope(s):** billing:read

    Downloads every call a Detailed invoice charges, as CSV. The invoice's
    PDF lists up to 5,000 calls; this file lists them all. It is the same file
    the portal offers and the invoice email attaches when it is under 10 MB.

    One row per call, after a header row:

    | Column | Holds |
    |---|---|
    | `Date / Time` | When the call started, on the invoice's clock (`YYYY-MM-DD HH:MM:SS`). |
    | `Time Zone` | That clock, as an IANA zone. |
    | `Number Dialled` | The number called. |
    | `Duration (seconds)` | The call's length. |
    | `Call Class` | The class the call is billed under, as the invoice names it. |
    | `Charge (excl. GST)` | The call's charge in dollars, to $0.0001. |
    | `Included` | `Yes` when a plan included the call, which then charges `0.0000`. |

    A Summary invoice, an invoice with no calls, a draft, or an invoice
    outside your account returns `404`.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
     """


    return sync_detailed(
        invoice_id=invoice_id,
client=client,

    ).parsed

async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | str]:
    """ Download Invoice Calls CSV

     >**Required Scope(s):** billing:read

    Downloads every call a Detailed invoice charges, as CSV. The invoice's
    PDF lists up to 5,000 calls; this file lists them all. It is the same file
    the portal offers and the invoice email attaches when it is under 10 MB.

    One row per call, after a header row:

    | Column | Holds |
    |---|---|
    | `Date / Time` | When the call started, on the invoice's clock (`YYYY-MM-DD HH:MM:SS`). |
    | `Time Zone` | That clock, as an IANA zone. |
    | `Number Dialled` | The number called. |
    | `Duration (seconds)` | The call's length. |
    | `Call Class` | The class the call is billed under, as the invoice names it. |
    | `Charge (excl. GST)` | The call's charge in dollars, to $0.0001. |
    | `Included` | `Yes` when a plan included the call, which then charges `0.0000`. |

    A Summary invoice, an invoice with no calls, a draft, or an invoice
    outside your account returns `404`.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient,

) -> Error | str | None:
    """ Download Invoice Calls CSV

     >**Required Scope(s):** billing:read

    Downloads every call a Detailed invoice charges, as CSV. The invoice's
    PDF lists up to 5,000 calls; this file lists them all. It is the same file
    the portal offers and the invoice email attaches when it is under 10 MB.

    One row per call, after a header row:

    | Column | Holds |
    |---|---|
    | `Date / Time` | When the call started, on the invoice's clock (`YYYY-MM-DD HH:MM:SS`). |
    | `Time Zone` | That clock, as an IANA zone. |
    | `Number Dialled` | The number called. |
    | `Duration (seconds)` | The call's length. |
    | `Call Class` | The class the call is billed under, as the invoice names it. |
    | `Charge (excl. GST)` | The call's charge in dollars, to $0.0001. |
    | `Included` | `Yes` when a plan included the call, which then charges `0.0000`. |

    A Summary invoice, an invoice with no calls, a draft, or an invoice
    outside your account returns `404`.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
client=client,

    )).parsed
