from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_charges_response_200 import ListChargesResponse200
from ...models.list_charges_service_type import check_list_charges_service_type
from ...models.list_charges_service_type import ListChargesServiceType
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    service_type: ListChargesServiceType | Unset = UNSET,
    service: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    raised_from: datetime.date | Unset = UNSET,
    raised_to: datetime.date | Unset = UNSET,
    invoice_id: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["type"] = type_

    params["status"] = status

    json_service_type: str | Unset = UNSET
    if not isinstance(service_type, Unset):
        json_service_type = service_type

    params["serviceType"] = json_service_type

    params["service"] = service

    params["externalRef"] = external_ref

    params["endUser"] = end_user

    json_raised_from: str | Unset = UNSET
    if not isinstance(raised_from, Unset):
        json_raised_from = raised_from.isoformat()
    params["raisedFrom"] = json_raised_from

    json_raised_to: str | Unset = UNSET
    if not isinstance(raised_to, Unset):
        json_raised_to = raised_to.isoformat()
    params["raisedTo"] = json_raised_to

    params["invoiceId"] = invoice_id

    params["page"] = page

    params["perPage"] = per_page


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/charges",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListChargesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListChargesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListChargesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    service_type: ListChargesServiceType | Unset = UNSET,
    service: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    raised_from: datetime.date | Unset = UNSET,
    raised_to: datetime.date | Unset = UNSET,
    invoice_id: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListChargesResponse200]:
    """ List Charges

     >**Required Scope(s):** billing:read

    Returns the one-off charges on your account, newest raised first, from
    the moment each is raised: setup fees, early terminations, port fees,
    charges on tickets and so on. You can pass a charge on to your own
    customer without waiting for our invoice. Each charge stays on the list
    once it is invoiced, with the invoice that carries it. `charge.raised`
    tells you of a new one as it happens.

    A product's setup fee is on the list from the day its service starts.
    The bill run works it out, so it sends no `charge.raised`.

    Args:
        type_ (str | Unset):
        status (str | Unset):
        service_type (ListChargesServiceType | Unset):
        service (str | Unset):
        external_ref (str | Unset):
        end_user (str | Unset):
        raised_from (datetime.date | Unset):
        raised_to (datetime.date | Unset):
        invoice_id (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListChargesResponse200]
     """


    kwargs = _get_kwargs(
        type_=type_,
status=status,
service_type=service_type,
service=service,
external_ref=external_ref,
end_user=end_user,
raised_from=raised_from,
raised_to=raised_to,
invoice_id=invoice_id,
page=page,
per_page=per_page,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    service_type: ListChargesServiceType | Unset = UNSET,
    service: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    raised_from: datetime.date | Unset = UNSET,
    raised_to: datetime.date | Unset = UNSET,
    invoice_id: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListChargesResponse200 | None:
    """ List Charges

     >**Required Scope(s):** billing:read

    Returns the one-off charges on your account, newest raised first, from
    the moment each is raised: setup fees, early terminations, port fees,
    charges on tickets and so on. You can pass a charge on to your own
    customer without waiting for our invoice. Each charge stays on the list
    once it is invoiced, with the invoice that carries it. `charge.raised`
    tells you of a new one as it happens.

    A product's setup fee is on the list from the day its service starts.
    The bill run works it out, so it sends no `charge.raised`.

    Args:
        type_ (str | Unset):
        status (str | Unset):
        service_type (ListChargesServiceType | Unset):
        service (str | Unset):
        external_ref (str | Unset):
        end_user (str | Unset):
        raised_from (datetime.date | Unset):
        raised_to (datetime.date | Unset):
        invoice_id (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListChargesResponse200
     """


    return sync_detailed(
        client=client,
type_=type_,
status=status,
service_type=service_type,
service=service,
external_ref=external_ref,
end_user=end_user,
raised_from=raised_from,
raised_to=raised_to,
invoice_id=invoice_id,
page=page,
per_page=per_page,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    service_type: ListChargesServiceType | Unset = UNSET,
    service: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    raised_from: datetime.date | Unset = UNSET,
    raised_to: datetime.date | Unset = UNSET,
    invoice_id: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Response[Error | ListChargesResponse200]:
    """ List Charges

     >**Required Scope(s):** billing:read

    Returns the one-off charges on your account, newest raised first, from
    the moment each is raised: setup fees, early terminations, port fees,
    charges on tickets and so on. You can pass a charge on to your own
    customer without waiting for our invoice. Each charge stays on the list
    once it is invoiced, with the invoice that carries it. `charge.raised`
    tells you of a new one as it happens.

    A product's setup fee is on the list from the day its service starts.
    The bill run works it out, so it sends no `charge.raised`.

    Args:
        type_ (str | Unset):
        status (str | Unset):
        service_type (ListChargesServiceType | Unset):
        service (str | Unset):
        external_ref (str | Unset):
        end_user (str | Unset):
        raised_from (datetime.date | Unset):
        raised_to (datetime.date | Unset):
        invoice_id (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListChargesResponse200]
     """


    kwargs = _get_kwargs(
        type_=type_,
status=status,
service_type=service_type,
service=service,
external_ref=external_ref,
end_user=end_user,
raised_from=raised_from,
raised_to=raised_to,
invoice_id=invoice_id,
page=page,
per_page=per_page,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    type_: str | Unset = UNSET,
    status: str | Unset = UNSET,
    service_type: ListChargesServiceType | Unset = UNSET,
    service: str | Unset = UNSET,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,
    raised_from: datetime.date | Unset = UNSET,
    raised_to: datetime.date | Unset = UNSET,
    invoice_id: str | Unset = UNSET,
    page: int | Unset = 1,
    per_page: int | Unset = 50,

) -> Error | ListChargesResponse200 | None:
    """ List Charges

     >**Required Scope(s):** billing:read

    Returns the one-off charges on your account, newest raised first, from
    the moment each is raised: setup fees, early terminations, port fees,
    charges on tickets and so on. You can pass a charge on to your own
    customer without waiting for our invoice. Each charge stays on the list
    once it is invoiced, with the invoice that carries it. `charge.raised`
    tells you of a new one as it happens.

    A product's setup fee is on the list from the day its service starts.
    The bill run works it out, so it sends no `charge.raised`.

    Args:
        type_ (str | Unset):
        status (str | Unset):
        service_type (ListChargesServiceType | Unset):
        service (str | Unset):
        external_ref (str | Unset):
        end_user (str | Unset):
        raised_from (datetime.date | Unset):
        raised_to (datetime.date | Unset):
        invoice_id (str | Unset):
        page (int | Unset):  Default: 1.
        per_page (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListChargesResponse200
     """


    return (await asyncio_detailed(
        client=client,
type_=type_,
status=status,
service_type=service_type,
service=service,
external_ref=external_ref,
end_user=end_user,
raised_from=raised_from,
raised_to=raised_to,
invoice_id=invoice_id,
page=page,
per_page=per_page,

    )).parsed
