from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.invoice_group_input import InvoiceGroupInput
from ...models.update_end_user_invoice_group_response_200 import UpdateEndUserInvoiceGroupResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    group_id: UUID,
    *,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/end-users/{end_user}/invoice-groups/{group_id}".format(end_user=quote(str(end_user), safe=""),group_id=quote(str(group_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateEndUserInvoiceGroupResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateEndUserInvoiceGroupResponse200.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateEndUserInvoiceGroupResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    group_id: UUID,
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserInvoiceGroupResponse200]:
    """ Update End User Invoice Group

     >**Required Scope(s):** retail:update

    Renames one of this end user's groups, or changes its description, PO
    number or cost centre. Only the fields you send change. The change
    applies from the next invoice. Issued invoices keep their values.

    Args:
        end_user (str):
        group_id (UUID):
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserInvoiceGroupResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
group_id=group_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    group_id: UUID,
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserInvoiceGroupResponse200 | None:
    """ Update End User Invoice Group

     >**Required Scope(s):** retail:update

    Renames one of this end user's groups, or changes its description, PO
    number or cost centre. Only the fields you send change. The change
    applies from the next invoice. Issued invoices keep their values.

    Args:
        end_user (str):
        group_id (UUID):
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserInvoiceGroupResponse200
     """


    return sync_detailed(
        end_user=end_user,
group_id=group_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    group_id: UUID,
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserInvoiceGroupResponse200]:
    """ Update End User Invoice Group

     >**Required Scope(s):** retail:update

    Renames one of this end user's groups, or changes its description, PO
    number or cost centre. Only the fields you send change. The change
    applies from the next invoice. Issued invoices keep their values.

    Args:
        end_user (str):
        group_id (UUID):
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserInvoiceGroupResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
group_id=group_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    group_id: UUID,
    *,
    client: AuthenticatedClient,
    body: InvoiceGroupInput,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserInvoiceGroupResponse200 | None:
    """ Update End User Invoice Group

     >**Required Scope(s):** retail:update

    Renames one of this end user's groups, or changes its description, PO
    number or cost centre. Only the fields you send change. The change
    applies from the next invoice. Issued invoices keep their values.

    Args:
        end_user (str):
        group_id (UUID):
        idempotency_key (str | Unset):
        body (InvoiceGroupInput): A group's fields. On create, `name` is required. On update, only
            the fields you send change. A blank or null description, PO or cost centre clears it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserInvoiceGroupResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
group_id=group_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
