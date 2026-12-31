from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.change_end_user_charge_body import ChangeEndUserChargeBody
from ...models.change_end_user_charge_response_200 import ChangeEndUserChargeResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    charge_id: UUID,
    *,
    body: ChangeEndUserChargeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/end-users/{end_user}/charges/{charge_id}".format(end_user=quote(str(end_user), safe=""),charge_id=quote(str(charge_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ChangeEndUserChargeResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = ChangeEndUserChargeResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ChangeEndUserChargeResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    charge_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ChangeEndUserChargeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[ChangeEndUserChargeResponse200 | Error]:
    """ Change a Charge

     >**Required Scope(s):** retail:update

    Changes the fields you send. The rest stay. `amount` is **ex-GST**.

    Once an invoice carries the charge, these limits apply.

    - A **once-off** charge can no longer change. The call answers 422.
    - A **recurring** charge can change only its `description`, `amount`
      (for periods not yet charged) and `endsOn`. Sending `startsOn`,
      `billing` or `billFrom` answers 422.

    Args:
        end_user (str):
        charge_id (UUID):
        idempotency_key (str | Unset):
        body (ChangeEndUserChargeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChangeEndUserChargeResponse200 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
charge_id=charge_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    charge_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ChangeEndUserChargeBody,
    idempotency_key: str | Unset = UNSET,

) -> ChangeEndUserChargeResponse200 | Error | None:
    """ Change a Charge

     >**Required Scope(s):** retail:update

    Changes the fields you send. The rest stay. `amount` is **ex-GST**.

    Once an invoice carries the charge, these limits apply.

    - A **once-off** charge can no longer change. The call answers 422.
    - A **recurring** charge can change only its `description`, `amount`
      (for periods not yet charged) and `endsOn`. Sending `startsOn`,
      `billing` or `billFrom` answers 422.

    Args:
        end_user (str):
        charge_id (UUID):
        idempotency_key (str | Unset):
        body (ChangeEndUserChargeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChangeEndUserChargeResponse200 | Error
     """


    return sync_detailed(
        end_user=end_user,
charge_id=charge_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    charge_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ChangeEndUserChargeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[ChangeEndUserChargeResponse200 | Error]:
    """ Change a Charge

     >**Required Scope(s):** retail:update

    Changes the fields you send. The rest stay. `amount` is **ex-GST**.

    Once an invoice carries the charge, these limits apply.

    - A **once-off** charge can no longer change. The call answers 422.
    - A **recurring** charge can change only its `description`, `amount`
      (for periods not yet charged) and `endsOn`. Sending `startsOn`,
      `billing` or `billFrom` answers 422.

    Args:
        end_user (str):
        charge_id (UUID):
        idempotency_key (str | Unset):
        body (ChangeEndUserChargeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChangeEndUserChargeResponse200 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
charge_id=charge_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    charge_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ChangeEndUserChargeBody,
    idempotency_key: str | Unset = UNSET,

) -> ChangeEndUserChargeResponse200 | Error | None:
    """ Change a Charge

     >**Required Scope(s):** retail:update

    Changes the fields you send. The rest stay. `amount` is **ex-GST**.

    Once an invoice carries the charge, these limits apply.

    - A **once-off** charge can no longer change. The call answers 422.
    - A **recurring** charge can change only its `description`, `amount`
      (for periods not yet charged) and `endsOn`. Sending `startsOn`,
      `billing` or `billFrom` answers 422.

    Args:
        end_user (str):
        charge_id (UUID):
        idempotency_key (str | Unset):
        body (ChangeEndUserChargeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChangeEndUserChargeResponse200 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
charge_id=charge_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
