from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.preview_end_user_invoice_response_200 import PreviewEndUserInvoiceResponse200
from typing import cast



def _get_kwargs(
    end_user: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/{end_user}/invoices/preview".format(end_user=quote(str(end_user), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PreviewEndUserInvoiceResponse200 | None:
    if response.status_code == 200:
        response_200 = PreviewEndUserInvoiceResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PreviewEndUserInvoiceResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | PreviewEndUserInvoiceResponse200]:
    """ Preview an End User's Next Invoice

     >**Required Scope(s):** retail:read

    Shows what the bill run would put on the invoice for the end user's
    current billing period if it ran now. `periodStart` and `periodEnd` are
    its dates: the calendar month, or from their billing day when that is
    not the 1st. It is built from the bill run's own lines, and it saves nothing. Usage
    runs to `usageTo`, so the figures can change before the invoice issues.
    `held` says the bill run would hold the invoice for approval, with what
    is `unpriced`.

    A `status` other than `preview` says why there is nothing to show. The
    period is already invoiced, there is nothing to bill, or their final
    invoice has issued. A suspended end user is invoiced as usual, so is
    previewed as usual.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PreviewEndUserInvoiceResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Error | PreviewEndUserInvoiceResponse200 | None:
    """ Preview an End User's Next Invoice

     >**Required Scope(s):** retail:read

    Shows what the bill run would put on the invoice for the end user's
    current billing period if it ran now. `periodStart` and `periodEnd` are
    its dates: the calendar month, or from their billing day when that is
    not the 1st. It is built from the bill run's own lines, and it saves nothing. Usage
    runs to `usageTo`, so the figures can change before the invoice issues.
    `held` says the bill run would hold the invoice for approval, with what
    is `unpriced`.

    A `status` other than `preview` says why there is nothing to show. The
    period is already invoiced, there is nothing to bill, or their final
    invoice has issued. A suspended end user is invoiced as usual, so is
    previewed as usual.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PreviewEndUserInvoiceResponse200
     """


    return sync_detailed(
        end_user=end_user,
client=client,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | PreviewEndUserInvoiceResponse200]:
    """ Preview an End User's Next Invoice

     >**Required Scope(s):** retail:read

    Shows what the bill run would put on the invoice for the end user's
    current billing period if it ran now. `periodStart` and `periodEnd` are
    its dates: the calendar month, or from their billing day when that is
    not the 1st. It is built from the bill run's own lines, and it saves nothing. Usage
    runs to `usageTo`, so the figures can change before the invoice issues.
    `held` says the bill run would hold the invoice for approval, with what
    is `unpriced`.

    A `status` other than `preview` says why there is nothing to show. The
    period is already invoiced, there is nothing to bill, or their final
    invoice has issued. A suspended end user is invoiced as usual, so is
    previewed as usual.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PreviewEndUserInvoiceResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Error | PreviewEndUserInvoiceResponse200 | None:
    """ Preview an End User's Next Invoice

     >**Required Scope(s):** retail:read

    Shows what the bill run would put on the invoice for the end user's
    current billing period if it ran now. `periodStart` and `periodEnd` are
    its dates: the calendar month, or from their billing day when that is
    not the 1st. It is built from the bill run's own lines, and it saves nothing. Usage
    runs to `usageTo`, so the figures can change before the invoice issues.
    `held` says the bill run would hold the invoice for approval, with what
    is `unpriced`.

    A `status` other than `preview` says why there is nothing to show. The
    period is already invoiced, there is nothing to bill, or their final
    invoice has issued. A suspended end user is invoiced as usual, so is
    previewed as usual.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PreviewEndUserInvoiceResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,

    )).parsed
