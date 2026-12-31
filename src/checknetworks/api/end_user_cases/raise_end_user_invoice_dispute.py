from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.raise_end_user_invoice_dispute_body import RaiseEndUserInvoiceDisputeBody
from ...models.raise_end_user_invoice_dispute_response_201 import RaiseEndUserInvoiceDisputeResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    invoice_id: str,
    *,
    body: RaiseEndUserInvoiceDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/invoices/{invoice_id}/disputes".format(invoice_id=quote(str(invoice_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RaiseEndUserInvoiceDisputeResponse201 | None:
    if response.status_code == 201:
        response_201 = RaiseEndUserInvoiceDisputeResponse201.from_dict(response.json())



        return response_201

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RaiseEndUserInvoiceDisputeResponse201]:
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
    body: RaiseEndUserInvoiceDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RaiseEndUserInvoiceDisputeResponse201]:
    """ Raise an End-User Dispute

     >**Required Scope(s):** retail-cases:update

    Disputes all or part of an invoice, or one line of it, as the end user's
    own login, the same as **Dispute This Invoice** in your end-user portal.
    While the dispute is open, automatic payment does not take the disputed
    amount, and payment reminders leave it out. It opens a support ticket
    with you only when you take your end users' tickets. We send the
    `endUser.dispute.raised` webhook.

    Past the dispute window, or for more than is disputable, this answers
    `422` naming `reason` or `amount`. A login without the Billing permission
    answers `422` naming `portalUser`. An archived end user answers `409`.

    You decide the dispute, in the portal or with the calls under
    `/end-users/disputes/{id}`.

    **Your obligations.** A dispute handled through the API carries the
    same obligations as one handled in the portal. These are the
    complaints-handling and financial hardship rules you are bound by as the
    end user's supplier. You are responsible for meeting them.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RaiseEndUserInvoiceDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RaiseEndUserInvoiceDisputeResponse201]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    body: RaiseEndUserInvoiceDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RaiseEndUserInvoiceDisputeResponse201 | None:
    """ Raise an End-User Dispute

     >**Required Scope(s):** retail-cases:update

    Disputes all or part of an invoice, or one line of it, as the end user's
    own login, the same as **Dispute This Invoice** in your end-user portal.
    While the dispute is open, automatic payment does not take the disputed
    amount, and payment reminders leave it out. It opens a support ticket
    with you only when you take your end users' tickets. We send the
    `endUser.dispute.raised` webhook.

    Past the dispute window, or for more than is disputable, this answers
    `422` naming `reason` or `amount`. A login without the Billing permission
    answers `422` naming `portalUser`. An archived end user answers `409`.

    You decide the dispute, in the portal or with the calls under
    `/end-users/disputes/{id}`.

    **Your obligations.** A dispute handled through the API carries the
    same obligations as one handled in the portal. These are the
    complaints-handling and financial hardship rules you are bound by as the
    end user's supplier. You are responsible for meeting them.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RaiseEndUserInvoiceDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RaiseEndUserInvoiceDisputeResponse201
     """


    return sync_detailed(
        invoice_id=invoice_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    body: RaiseEndUserInvoiceDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RaiseEndUserInvoiceDisputeResponse201]:
    """ Raise an End-User Dispute

     >**Required Scope(s):** retail-cases:update

    Disputes all or part of an invoice, or one line of it, as the end user's
    own login, the same as **Dispute This Invoice** in your end-user portal.
    While the dispute is open, automatic payment does not take the disputed
    amount, and payment reminders leave it out. It opens a support ticket
    with you only when you take your end users' tickets. We send the
    `endUser.dispute.raised` webhook.

    Past the dispute window, or for more than is disputable, this answers
    `422` naming `reason` or `amount`. A login without the Billing permission
    answers `422` naming `portalUser`. An archived end user answers `409`.

    You decide the dispute, in the portal or with the calls under
    `/end-users/disputes/{id}`.

    **Your obligations.** A dispute handled through the API carries the
    same obligations as one handled in the portal. These are the
    complaints-handling and financial hardship rules you are bound by as the
    end user's supplier. You are responsible for meeting them.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RaiseEndUserInvoiceDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RaiseEndUserInvoiceDisputeResponse201]
     """


    kwargs = _get_kwargs(
        invoice_id=invoice_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    body: RaiseEndUserInvoiceDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | RaiseEndUserInvoiceDisputeResponse201 | None:
    """ Raise an End-User Dispute

     >**Required Scope(s):** retail-cases:update

    Disputes all or part of an invoice, or one line of it, as the end user's
    own login, the same as **Dispute This Invoice** in your end-user portal.
    While the dispute is open, automatic payment does not take the disputed
    amount, and payment reminders leave it out. It opens a support ticket
    with you only when you take your end users' tickets. We send the
    `endUser.dispute.raised` webhook.

    Past the dispute window, or for more than is disputable, this answers
    `422` naming `reason` or `amount`. A login without the Billing permission
    answers `422` naming `portalUser`. An archived end user answers `409`.

    You decide the dispute, in the portal or with the calls under
    `/end-users/disputes/{id}`.

    **Your obligations.** A dispute handled through the API carries the
    same obligations as one handled in the portal. These are the
    complaints-handling and financial hardship rules you are bound by as the
    end user's supplier. You are responsible for meeting them.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (RaiseEndUserInvoiceDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RaiseEndUserInvoiceDisputeResponse201
     """


    return (await asyncio_detailed(
        invoice_id=invoice_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
