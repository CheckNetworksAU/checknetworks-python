from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_end_user_usage_response_201 import AddEndUserUsageResponse201
from ...models.end_user_usage_input import EndUserUsageInput
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: EndUserUsageInput,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/usage".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddEndUserUsageResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddEndUserUsageResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddEndUserUsageResponse201 | Error]:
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
    body: EndUserUsageInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddEndUserUsageResponse201 | Error]:
    """ Add Own Usage for an End User

     >**Required Scope(s):** retail:create

    Adds one record of usage you rated yourself, such as managed-service
    hours, seats or a third-party feed. We bill it on the end user's next
    invoice, at your unit price ex GST. It is locked once a held or issued
    invoice carries it.

    The call is refused when the usage date is in the future, or in a bill
    period the end user already has a held or issued invoice for. It is also
    refused for a `reference` you already added on your account.

    Once the end user is finally invoiced, a usage date after their last end
    date is refused too, because no invoice would bill it. The error says
    "This end user has had their final invoice, so usage after ... can't be
    added."

    An `Idempotency-Key` is required. A retry with the same key returns the
    first answer and never adds the record twice.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (EndUserUsageInput): One record of usage you rated yourself. The unit price is in
            dollars, ex GST, as the portal takes it. A record can come to at most $999,999.99. We
            refuse a `description`, `unit` or `reference` that names the phone number of a listed
            support service, such as 1800RESPECT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddEndUserUsageResponse201 | Error]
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
    body: EndUserUsageInput,
    idempotency_key: str | Unset = UNSET,

) -> AddEndUserUsageResponse201 | Error | None:
    """ Add Own Usage for an End User

     >**Required Scope(s):** retail:create

    Adds one record of usage you rated yourself, such as managed-service
    hours, seats or a third-party feed. We bill it on the end user's next
    invoice, at your unit price ex GST. It is locked once a held or issued
    invoice carries it.

    The call is refused when the usage date is in the future, or in a bill
    period the end user already has a held or issued invoice for. It is also
    refused for a `reference` you already added on your account.

    Once the end user is finally invoiced, a usage date after their last end
    date is refused too, because no invoice would bill it. The error says
    "This end user has had their final invoice, so usage after ... can't be
    added."

    An `Idempotency-Key` is required. A retry with the same key returns the
    first answer and never adds the record twice.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (EndUserUsageInput): One record of usage you rated yourself. The unit price is in
            dollars, ex GST, as the portal takes it. A record can come to at most $999,999.99. We
            refuse a `description`, `unit` or `reference` that names the phone number of a listed
            support service, such as 1800RESPECT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddEndUserUsageResponse201 | Error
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
    body: EndUserUsageInput,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddEndUserUsageResponse201 | Error]:
    """ Add Own Usage for an End User

     >**Required Scope(s):** retail:create

    Adds one record of usage you rated yourself, such as managed-service
    hours, seats or a third-party feed. We bill it on the end user's next
    invoice, at your unit price ex GST. It is locked once a held or issued
    invoice carries it.

    The call is refused when the usage date is in the future, or in a bill
    period the end user already has a held or issued invoice for. It is also
    refused for a `reference` you already added on your account.

    Once the end user is finally invoiced, a usage date after their last end
    date is refused too, because no invoice would bill it. The error says
    "This end user has had their final invoice, so usage after ... can't be
    added."

    An `Idempotency-Key` is required. A retry with the same key returns the
    first answer and never adds the record twice.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (EndUserUsageInput): One record of usage you rated yourself. The unit price is in
            dollars, ex GST, as the portal takes it. A record can come to at most $999,999.99. We
            refuse a `description`, `unit` or `reference` that names the phone number of a listed
            support service, such as 1800RESPECT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddEndUserUsageResponse201 | Error]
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
    body: EndUserUsageInput,
    idempotency_key: str | Unset = UNSET,

) -> AddEndUserUsageResponse201 | Error | None:
    """ Add Own Usage for an End User

     >**Required Scope(s):** retail:create

    Adds one record of usage you rated yourself, such as managed-service
    hours, seats or a third-party feed. We bill it on the end user's next
    invoice, at your unit price ex GST. It is locked once a held or issued
    invoice carries it.

    The call is refused when the usage date is in the future, or in a bill
    period the end user already has a held or issued invoice for. It is also
    refused for a `reference` you already added on your account.

    Once the end user is finally invoiced, a usage date after their last end
    date is refused too, because no invoice would bill it. The error says
    "This end user has had their final invoice, so usage after ... can't be
    added."

    An `Idempotency-Key` is required. A retry with the same key returns the
    first answer and never adds the record twice.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (EndUserUsageInput): One record of usage you rated yourself. The unit price is in
            dollars, ex GST, as the portal takes it. A record can come to at most $999,999.99. We
            refuse a `description`, `unit` or `reference` that names the phone number of a listed
            support service, such as 1800RESPECT.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddEndUserUsageResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
