from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.check_end_user_final_invoice_response_200 import CheckEndUserFinalInvoiceResponse200
from ...models.error import Error
from typing import cast



def _get_kwargs(
    end_user: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/{end_user}/invoices/final".format(end_user=quote(str(end_user), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CheckEndUserFinalInvoiceResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = CheckEndUserFinalInvoiceResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CheckEndUserFinalInvoiceResponse200 | Error]:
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

) -> Response[CheckEndUserFinalInvoiceResponse200 | Error]:
    """ Check an End User's Final Invoice

     >**Required Scope(s):** retail:read

    Checks whether the end user's final invoice can be issued now. It can
    once every service assigned to them and every recurring charge of your
    own has an end date. The usage window after the last of those dates must
    also have passed. The window is three days by default, because usage
    takes that long to arrive.

    Otherwise `finalInvoiceReasons` says what is still open, each with a
    stable `code`. `finalInvoiceEarliestDate` gives the earliest date it can
    be issued, when that is known.

    The codes are `final_invoice_already_issued`, `service_without_end_date`,
    `charge_without_end_date`, `nothing_to_bill` and `usage_window_open`. We
    may add new codes.

    Sometimes your last invoice to the end user already billed everything
    through the last end date, because the monthly bill run got there first.
    Then `finalInvoiceAllowed` is true and `finalInvoiceReasons` holds one
    reason, `already_billed_through_end`. Issuing makes no new invoice, and
    marks the end user finally invoiced.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckEndUserFinalInvoiceResponse200 | Error]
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

) -> CheckEndUserFinalInvoiceResponse200 | Error | None:
    """ Check an End User's Final Invoice

     >**Required Scope(s):** retail:read

    Checks whether the end user's final invoice can be issued now. It can
    once every service assigned to them and every recurring charge of your
    own has an end date. The usage window after the last of those dates must
    also have passed. The window is three days by default, because usage
    takes that long to arrive.

    Otherwise `finalInvoiceReasons` says what is still open, each with a
    stable `code`. `finalInvoiceEarliestDate` gives the earliest date it can
    be issued, when that is known.

    The codes are `final_invoice_already_issued`, `service_without_end_date`,
    `charge_without_end_date`, `nothing_to_bill` and `usage_window_open`. We
    may add new codes.

    Sometimes your last invoice to the end user already billed everything
    through the last end date, because the monthly bill run got there first.
    Then `finalInvoiceAllowed` is true and `finalInvoiceReasons` holds one
    reason, `already_billed_through_end`. Issuing makes no new invoice, and
    marks the end user finally invoiced.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckEndUserFinalInvoiceResponse200 | Error
     """


    return sync_detailed(
        end_user=end_user,
client=client,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Response[CheckEndUserFinalInvoiceResponse200 | Error]:
    """ Check an End User's Final Invoice

     >**Required Scope(s):** retail:read

    Checks whether the end user's final invoice can be issued now. It can
    once every service assigned to them and every recurring charge of your
    own has an end date. The usage window after the last of those dates must
    also have passed. The window is three days by default, because usage
    takes that long to arrive.

    Otherwise `finalInvoiceReasons` says what is still open, each with a
    stable `code`. `finalInvoiceEarliestDate` gives the earliest date it can
    be issued, when that is known.

    The codes are `final_invoice_already_issued`, `service_without_end_date`,
    `charge_without_end_date`, `nothing_to_bill` and `usage_window_open`. We
    may add new codes.

    Sometimes your last invoice to the end user already billed everything
    through the last end date, because the monthly bill run got there first.
    Then `finalInvoiceAllowed` is true and `finalInvoiceReasons` holds one
    reason, `already_billed_through_end`. Issuing makes no new invoice, and
    marks the end user finally invoiced.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CheckEndUserFinalInvoiceResponse200 | Error]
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

) -> CheckEndUserFinalInvoiceResponse200 | Error | None:
    """ Check an End User's Final Invoice

     >**Required Scope(s):** retail:read

    Checks whether the end user's final invoice can be issued now. It can
    once every service assigned to them and every recurring charge of your
    own has an end date. The usage window after the last of those dates must
    also have passed. The window is three days by default, because usage
    takes that long to arrive.

    Otherwise `finalInvoiceReasons` says what is still open, each with a
    stable `code`. `finalInvoiceEarliestDate` gives the earliest date it can
    be issued, when that is known.

    The codes are `final_invoice_already_issued`, `service_without_end_date`,
    `charge_without_end_date`, `nothing_to_bill` and `usage_window_open`. We
    may add new codes.

    Sometimes your last invoice to the end user already billed everything
    through the last end date, because the monthly bill run got there first.
    Then `finalInvoiceAllowed` is true and `finalInvoiceReasons` holds one
    reason, `already_billed_through_end`. Issuing makes no new invoice, and
    marks the end user finally invoiced.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CheckEndUserFinalInvoiceResponse200 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,

    )).parsed
