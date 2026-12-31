from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_end_user_charge_body import AddEndUserChargeBody
from ...models.add_end_user_charge_response_201 import AddEndUserChargeResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: AddEndUserChargeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/charges".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddEndUserChargeResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddEndUserChargeResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddEndUserChargeResponse201 | Error]:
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
    body: AddEndUserChargeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddEndUserChargeResponse201 | Error]:
    """ Add a Charge

     >**Required Scope(s):** retail:create

    Adds a recurring or once-off charge to the end user's next bill. Send an
    `Idempotency-Key`, so a retry does not add it twice.

    `amount` is an **ex-GST** dollar amount, from 0.01 to 999,999.99. The
    portal's form takes it the same way. We add GST on the invoice.

    A recurring charge that starts before the end user's current billing
    period must say what to do with the months since then. The period is the
    calendar month, or runs from their billing day when that is not the 1st. Nothing back-bills by
    default. `billing`
    `start` bills every month since `startsOn`. `billing` `later` bills from
    `billFrom`, and it does not bill again the months you billed elsewhere.
    Leaving `billing` out for such a charge answers 422. A charge that
    starts in this period or later bills from its start.

    An archived end user answers 422. So does a `description` that names the
    phone number of a listed support service, such as 1800RESPECT.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (AddEndUserChargeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddEndUserChargeResponse201 | Error]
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
    body: AddEndUserChargeBody,
    idempotency_key: str | Unset = UNSET,

) -> AddEndUserChargeResponse201 | Error | None:
    """ Add a Charge

     >**Required Scope(s):** retail:create

    Adds a recurring or once-off charge to the end user's next bill. Send an
    `Idempotency-Key`, so a retry does not add it twice.

    `amount` is an **ex-GST** dollar amount, from 0.01 to 999,999.99. The
    portal's form takes it the same way. We add GST on the invoice.

    A recurring charge that starts before the end user's current billing
    period must say what to do with the months since then. The period is the
    calendar month, or runs from their billing day when that is not the 1st. Nothing back-bills by
    default. `billing`
    `start` bills every month since `startsOn`. `billing` `later` bills from
    `billFrom`, and it does not bill again the months you billed elsewhere.
    Leaving `billing` out for such a charge answers 422. A charge that
    starts in this period or later bills from its start.

    An archived end user answers 422. So does a `description` that names the
    phone number of a listed support service, such as 1800RESPECT.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (AddEndUserChargeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddEndUserChargeResponse201 | Error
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
    body: AddEndUserChargeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddEndUserChargeResponse201 | Error]:
    """ Add a Charge

     >**Required Scope(s):** retail:create

    Adds a recurring or once-off charge to the end user's next bill. Send an
    `Idempotency-Key`, so a retry does not add it twice.

    `amount` is an **ex-GST** dollar amount, from 0.01 to 999,999.99. The
    portal's form takes it the same way. We add GST on the invoice.

    A recurring charge that starts before the end user's current billing
    period must say what to do with the months since then. The period is the
    calendar month, or runs from their billing day when that is not the 1st. Nothing back-bills by
    default. `billing`
    `start` bills every month since `startsOn`. `billing` `later` bills from
    `billFrom`, and it does not bill again the months you billed elsewhere.
    Leaving `billing` out for such a charge answers 422. A charge that
    starts in this period or later bills from its start.

    An archived end user answers 422. So does a `description` that names the
    phone number of a listed support service, such as 1800RESPECT.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (AddEndUserChargeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddEndUserChargeResponse201 | Error]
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
    body: AddEndUserChargeBody,
    idempotency_key: str | Unset = UNSET,

) -> AddEndUserChargeResponse201 | Error | None:
    """ Add a Charge

     >**Required Scope(s):** retail:create

    Adds a recurring or once-off charge to the end user's next bill. Send an
    `Idempotency-Key`, so a retry does not add it twice.

    `amount` is an **ex-GST** dollar amount, from 0.01 to 999,999.99. The
    portal's form takes it the same way. We add GST on the invoice.

    A recurring charge that starts before the end user's current billing
    period must say what to do with the months since then. The period is the
    calendar month, or runs from their billing day when that is not the 1st. Nothing back-bills by
    default. `billing`
    `start` bills every month since `startsOn`. `billing` `later` bills from
    `billFrom`, and it does not bill again the months you billed elsewhere.
    Leaving `billing` out for such a charge answers 422. A charge that
    starts in this period or later bills from its start.

    An archived end user answers 422. So does a `description` that names the
    phone number of a listed support service, such as 1800RESPECT.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (AddEndUserChargeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddEndUserChargeResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
