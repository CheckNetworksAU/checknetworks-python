from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_end_user_ledger_adjustment_body import PostEndUserLedgerAdjustmentBody
from ...models.post_end_user_ledger_adjustment_response_200 import PostEndUserLedgerAdjustmentResponse200
from ...models.post_end_user_ledger_adjustment_response_201 import PostEndUserLedgerAdjustmentResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: PostEndUserLedgerAdjustmentBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/ledger/adjustments".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostEndUserLedgerAdjustmentResponse200 | PostEndUserLedgerAdjustmentResponse201 | None:
    if response.status_code == 200:
        response_200 = PostEndUserLedgerAdjustmentResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = PostEndUserLedgerAdjustmentResponse201.from_dict(response.json())



        return response_201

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostEndUserLedgerAdjustmentResponse200 | PostEndUserLedgerAdjustmentResponse201]:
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
    body: PostEndUserLedgerAdjustmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostEndUserLedgerAdjustmentResponse200 | PostEndUserLedgerAdjustmentResponse201]:
    """ Post an Adjustment to an End User's Account

     >**Required Scope(s):** retail:create

    Adjusts what the end user owes, and issues the document behind it in
    your name. A positive `amount` is a charge: it issues an invoice to the
    end user with one line, "Adjustment — " and your `reason`, numbered,
    taxed and due as your other invoices to them, and sends it as they get
    their invoices. While a detail that every bill must carry is missing, we
    make that invoice and hold it, and `entry` is null until we send it. See
    `GET /end-users/invoice-approvals`.

    A negative `amount` is a credit: it issues a credit note
    against the end user's invoice you name in `invoice`, or else their
    oldest invoice with an amount still uncredited, and comes off what they
    owe. The amount includes GST.

    A credit is refused with a 422 when the end user has no invoice to
    credit, or when it is more than the invoice has left to credit.

    Send an `Idempotency-Key`. It names the adjustment, so a retry with the
    same key returns the same document and answers 200.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (PostEndUserLedgerAdjustmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostEndUserLedgerAdjustmentResponse200 | PostEndUserLedgerAdjustmentResponse201]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: PostEndUserLedgerAdjustmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostEndUserLedgerAdjustmentResponse200 | PostEndUserLedgerAdjustmentResponse201 | None:
    """ Post an Adjustment to an End User's Account

     >**Required Scope(s):** retail:create

    Adjusts what the end user owes, and issues the document behind it in
    your name. A positive `amount` is a charge: it issues an invoice to the
    end user with one line, "Adjustment — " and your `reason`, numbered,
    taxed and due as your other invoices to them, and sends it as they get
    their invoices. While a detail that every bill must carry is missing, we
    make that invoice and hold it, and `entry` is null until we send it. See
    `GET /end-users/invoice-approvals`.

    A negative `amount` is a credit: it issues a credit note
    against the end user's invoice you name in `invoice`, or else their
    oldest invoice with an amount still uncredited, and comes off what they
    owe. The amount includes GST.

    A credit is refused with a 422 when the end user has no invoice to
    credit, or when it is more than the invoice has left to credit.

    Send an `Idempotency-Key`. It names the adjustment, so a retry with the
    same key returns the same document and answers 200.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (PostEndUserLedgerAdjustmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostEndUserLedgerAdjustmentResponse200 | PostEndUserLedgerAdjustmentResponse201
     """


    return sync_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: PostEndUserLedgerAdjustmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostEndUserLedgerAdjustmentResponse200 | PostEndUserLedgerAdjustmentResponse201]:
    """ Post an Adjustment to an End User's Account

     >**Required Scope(s):** retail:create

    Adjusts what the end user owes, and issues the document behind it in
    your name. A positive `amount` is a charge: it issues an invoice to the
    end user with one line, "Adjustment — " and your `reason`, numbered,
    taxed and due as your other invoices to them, and sends it as they get
    their invoices. While a detail that every bill must carry is missing, we
    make that invoice and hold it, and `entry` is null until we send it. See
    `GET /end-users/invoice-approvals`.

    A negative `amount` is a credit: it issues a credit note
    against the end user's invoice you name in `invoice`, or else their
    oldest invoice with an amount still uncredited, and comes off what they
    owe. The amount includes GST.

    A credit is refused with a 422 when the end user has no invoice to
    credit, or when it is more than the invoice has left to credit.

    Send an `Idempotency-Key`. It names the adjustment, so a retry with the
    same key returns the same document and answers 200.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (PostEndUserLedgerAdjustmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostEndUserLedgerAdjustmentResponse200 | PostEndUserLedgerAdjustmentResponse201]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: PostEndUserLedgerAdjustmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostEndUserLedgerAdjustmentResponse200 | PostEndUserLedgerAdjustmentResponse201 | None:
    """ Post an Adjustment to an End User's Account

     >**Required Scope(s):** retail:create

    Adjusts what the end user owes, and issues the document behind it in
    your name. A positive `amount` is a charge: it issues an invoice to the
    end user with one line, "Adjustment — " and your `reason`, numbered,
    taxed and due as your other invoices to them, and sends it as they get
    their invoices. While a detail that every bill must carry is missing, we
    make that invoice and hold it, and `entry` is null until we send it. See
    `GET /end-users/invoice-approvals`.

    A negative `amount` is a credit: it issues a credit note
    against the end user's invoice you name in `invoice`, or else their
    oldest invoice with an amount still uncredited, and comes off what they
    owe. The amount includes GST.

    A credit is refused with a 422 when the end user has no invoice to
    credit, or when it is more than the invoice has left to credit.

    Send an `Idempotency-Key`. It names the adjustment, so a retry with the
    same key returns the same document and answers 200.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (PostEndUserLedgerAdjustmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostEndUserLedgerAdjustmentResponse200 | PostEndUserLedgerAdjustmentResponse201
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
