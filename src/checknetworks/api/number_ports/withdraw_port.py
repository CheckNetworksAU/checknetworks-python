from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.withdraw_port_response_200 import WithdrawPortResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    reference: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ports/{reference}/withdraw".format(reference=quote(str(reference), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | WithdrawPortResponse200 | None:
    if response.status_code == 200:
        response_200 = WithdrawPortResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | WithdrawPortResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | WithdrawPortResponse200]:
    """ Withdraw a Port-In

     >**Required Scope(s):** voice:delete

    Withdraws a port-in you no longer want, before its cutover is locked in.
    The port-in terms allow this, and the portal offers it. The port moves to
    `cancelled`, and `statusReason` says you withdrew it. We send the step as
    `order.statusChanged` like any other.

    You can withdraw a port in these states:

    - `requested`, `submitted` and `confirmed` for a fixed line or a
      13, 1300 or 1800 number.
    - `ppv_sent` and `ppv_validated` for a mobile number.

    Once the port is `scheduled`, or a mobile port is `submitted_upstream`,
    the cutover is locked in. That is a 409 with the reason. So is a port that
    is complete, rejected or cancelled by us. A port-out is worked by our team
    and cannot be withdrawn here. That is a 409 too. Withdrawing a port you
    already withdrew answers 200 with the port.

    Args:
        reference (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WithdrawPortResponse200]
     """


    kwargs = _get_kwargs(
        reference=reference,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    reference: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | WithdrawPortResponse200 | None:
    """ Withdraw a Port-In

     >**Required Scope(s):** voice:delete

    Withdraws a port-in you no longer want, before its cutover is locked in.
    The port-in terms allow this, and the portal offers it. The port moves to
    `cancelled`, and `statusReason` says you withdrew it. We send the step as
    `order.statusChanged` like any other.

    You can withdraw a port in these states:

    - `requested`, `submitted` and `confirmed` for a fixed line or a
      13, 1300 or 1800 number.
    - `ppv_sent` and `ppv_validated` for a mobile number.

    Once the port is `scheduled`, or a mobile port is `submitted_upstream`,
    the cutover is locked in. That is a 409 with the reason. So is a port that
    is complete, rejected or cancelled by us. A port-out is worked by our team
    and cannot be withdrawn here. That is a 409 too. Withdrawing a port you
    already withdrew answers 200 with the port.

    Args:
        reference (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WithdrawPortResponse200
     """


    return sync_detailed(
        reference=reference,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    reference: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | WithdrawPortResponse200]:
    """ Withdraw a Port-In

     >**Required Scope(s):** voice:delete

    Withdraws a port-in you no longer want, before its cutover is locked in.
    The port-in terms allow this, and the portal offers it. The port moves to
    `cancelled`, and `statusReason` says you withdrew it. We send the step as
    `order.statusChanged` like any other.

    You can withdraw a port in these states:

    - `requested`, `submitted` and `confirmed` for a fixed line or a
      13, 1300 or 1800 number.
    - `ppv_sent` and `ppv_validated` for a mobile number.

    Once the port is `scheduled`, or a mobile port is `submitted_upstream`,
    the cutover is locked in. That is a 409 with the reason. So is a port that
    is complete, rejected or cancelled by us. A port-out is worked by our team
    and cannot be withdrawn here. That is a 409 too. Withdrawing a port you
    already withdrew answers 200 with the port.

    Args:
        reference (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WithdrawPortResponse200]
     """


    kwargs = _get_kwargs(
        reference=reference,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    reference: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | WithdrawPortResponse200 | None:
    """ Withdraw a Port-In

     >**Required Scope(s):** voice:delete

    Withdraws a port-in you no longer want, before its cutover is locked in.
    The port-in terms allow this, and the portal offers it. The port moves to
    `cancelled`, and `statusReason` says you withdrew it. We send the step as
    `order.statusChanged` like any other.

    You can withdraw a port in these states:

    - `requested`, `submitted` and `confirmed` for a fixed line or a
      13, 1300 or 1800 number.
    - `ppv_sent` and `ppv_validated` for a mobile number.

    Once the port is `scheduled`, or a mobile port is `submitted_upstream`,
    the cutover is locked in. That is a 409 with the reason. So is a port that
    is complete, rejected or cancelled by us. A port-out is worked by our team
    and cannot be withdrawn here. That is a 409 too. Withdrawing a port you
    already withdrew answers 200 with the port.

    Args:
        reference (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WithdrawPortResponse200
     """


    return (await asyncio_detailed(
        reference=reference,
client=client,
idempotency_key=idempotency_key,

    )).parsed
