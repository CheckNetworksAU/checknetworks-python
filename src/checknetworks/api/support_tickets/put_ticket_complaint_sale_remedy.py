from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.put_ticket_complaint_sale_remedy_body import PutTicketComplaintSaleRemedyBody
from ...models.put_ticket_complaint_sale_remedy_response_200 import PutTicketComplaintSaleRemedyResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    ticket_ref: str,
    *,
    body: PutTicketComplaintSaleRemedyBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/tickets/{ticket_ref}/complaint/sale-remedy".format(ticket_ref=quote(str(ticket_ref), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PutTicketComplaintSaleRemedyResponse200 | None:
    if response.status_code == 200:
        response_200 = PutTicketComplaintSaleRemedyResponse200.from_dict(response.json())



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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PutTicketComplaintSaleRemedyResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,
    body: PutTicketComplaintSaleRemedyBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutTicketComplaintSaleRemedyResponse200]:
    """ Record Inaccurate Information at Sale on a Complaint

     Marks your end user's complaint as one about inaccurate information at
    the sale, and records the remedy. It replaces what is recorded, so send
    every field again to add `remediedOn` later. With the `termination`
    remedy, the portal reminds you not to charge them an early termination
    fee when you end that service. What we charge you doesn't change. A
    ticket that isn't a complaint from one of your end users is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PutTicketComplaintSaleRemedyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutTicketComplaintSaleRemedyResponse200]
     """


    kwargs = _get_kwargs(
        ticket_ref=ticket_ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,
    body: PutTicketComplaintSaleRemedyBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutTicketComplaintSaleRemedyResponse200 | None:
    """ Record Inaccurate Information at Sale on a Complaint

     Marks your end user's complaint as one about inaccurate information at
    the sale, and records the remedy. It replaces what is recorded, so send
    every field again to add `remediedOn` later. With the `termination`
    remedy, the portal reminds you not to charge them an early termination
    fee when you end that service. What we charge you doesn't change. A
    ticket that isn't a complaint from one of your end users is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PutTicketComplaintSaleRemedyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutTicketComplaintSaleRemedyResponse200
     """


    return sync_detailed(
        ticket_ref=ticket_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,
    body: PutTicketComplaintSaleRemedyBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PutTicketComplaintSaleRemedyResponse200]:
    """ Record Inaccurate Information at Sale on a Complaint

     Marks your end user's complaint as one about inaccurate information at
    the sale, and records the remedy. It replaces what is recorded, so send
    every field again to add `remediedOn` later. With the `termination`
    remedy, the portal reminds you not to charge them an early termination
    fee when you end that service. What we charge you doesn't change. A
    ticket that isn't a complaint from one of your end users is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PutTicketComplaintSaleRemedyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutTicketComplaintSaleRemedyResponse200]
     """


    kwargs = _get_kwargs(
        ticket_ref=ticket_ref,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ticket_ref: str,
    *,
    client: AuthenticatedClient,
    body: PutTicketComplaintSaleRemedyBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PutTicketComplaintSaleRemedyResponse200 | None:
    """ Record Inaccurate Information at Sale on a Complaint

     Marks your end user's complaint as one about inaccurate information at
    the sale, and records the remedy. It replaces what is recorded, so send
    every field again to add `remediedOn` later. With the `termination`
    remedy, the portal reminds you not to charge them an early termination
    fee when you end that service. What we charge you doesn't change. A
    ticket that isn't a complaint from one of your end users is `409`.

    Args:
        ticket_ref (str):
        idempotency_key (str | Unset):
        body (PutTicketComplaintSaleRemedyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutTicketComplaintSaleRemedyResponse200
     """


    return (await asyncio_detailed(
        ticket_ref=ticket_ref,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
