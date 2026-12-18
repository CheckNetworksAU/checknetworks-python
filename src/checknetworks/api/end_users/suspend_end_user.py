from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.suspend_end_user_body import SuspendEndUserBody
from ...models.suspend_end_user_response_200 import SuspendEndUserResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: SuspendEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/suspend".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SuspendEndUserResponse200 | None:
    if response.status_code == 200:
        response_200 = SuspendEndUserResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SuspendEndUserResponse200]:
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
    body: SuspendEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SuspendEndUserResponse200]:
    """ Suspend an End User

     >**Required Scope(s):** end-users:update

    Suspends the end user, as **Suspend** on their page in the portal does.
    Use it for your own non-payment or abuse cases. Their voice services and
    VPN seats are cut off. Their data services keep running, because only we
    suspend a data service. When we suspend one, `suspensionTakesEffect` on
    `GET /data/services/{ref}` says how soon. A 000 call still goes
    through. An end user who is already suspended comes back as they stand.

    - An end user on the Priority Assistance register is suspended too, with
      the `reason` you give. We record the suspension and its reason
      against their registration, naming your API key.
    - An archived end user cannot be suspended. The call answers 409.
    - `reasonType` says why: `nonPayment` emails the end user that their
      services are suspended for an unpaid balance, listing each overdue
      invoice; `other` sends no email.
    - The call answers 422 on `reasonType`, with the reason in the message,
      while the end user has a financial hardship arrangement, proposed or in
      place, that doesn't include a temporary suspension, or an open dispute
      on one of their invoices.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (SuspendEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SuspendEndUserResponse200]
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
    body: SuspendEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SuspendEndUserResponse200 | None:
    """ Suspend an End User

     >**Required Scope(s):** end-users:update

    Suspends the end user, as **Suspend** on their page in the portal does.
    Use it for your own non-payment or abuse cases. Their voice services and
    VPN seats are cut off. Their data services keep running, because only we
    suspend a data service. When we suspend one, `suspensionTakesEffect` on
    `GET /data/services/{ref}` says how soon. A 000 call still goes
    through. An end user who is already suspended comes back as they stand.

    - An end user on the Priority Assistance register is suspended too, with
      the `reason` you give. We record the suspension and its reason
      against their registration, naming your API key.
    - An archived end user cannot be suspended. The call answers 409.
    - `reasonType` says why: `nonPayment` emails the end user that their
      services are suspended for an unpaid balance, listing each overdue
      invoice; `other` sends no email.
    - The call answers 422 on `reasonType`, with the reason in the message,
      while the end user has a financial hardship arrangement, proposed or in
      place, that doesn't include a temporary suspension, or an open dispute
      on one of their invoices.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (SuspendEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SuspendEndUserResponse200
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
    body: SuspendEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SuspendEndUserResponse200]:
    """ Suspend an End User

     >**Required Scope(s):** end-users:update

    Suspends the end user, as **Suspend** on their page in the portal does.
    Use it for your own non-payment or abuse cases. Their voice services and
    VPN seats are cut off. Their data services keep running, because only we
    suspend a data service. When we suspend one, `suspensionTakesEffect` on
    `GET /data/services/{ref}` says how soon. A 000 call still goes
    through. An end user who is already suspended comes back as they stand.

    - An end user on the Priority Assistance register is suspended too, with
      the `reason` you give. We record the suspension and its reason
      against their registration, naming your API key.
    - An archived end user cannot be suspended. The call answers 409.
    - `reasonType` says why: `nonPayment` emails the end user that their
      services are suspended for an unpaid balance, listing each overdue
      invoice; `other` sends no email.
    - The call answers 422 on `reasonType`, with the reason in the message,
      while the end user has a financial hardship arrangement, proposed or in
      place, that doesn't include a temporary suspension, or an open dispute
      on one of their invoices.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (SuspendEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SuspendEndUserResponse200]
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
    body: SuspendEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SuspendEndUserResponse200 | None:
    """ Suspend an End User

     >**Required Scope(s):** end-users:update

    Suspends the end user, as **Suspend** on their page in the portal does.
    Use it for your own non-payment or abuse cases. Their voice services and
    VPN seats are cut off. Their data services keep running, because only we
    suspend a data service. When we suspend one, `suspensionTakesEffect` on
    `GET /data/services/{ref}` says how soon. A 000 call still goes
    through. An end user who is already suspended comes back as they stand.

    - An end user on the Priority Assistance register is suspended too, with
      the `reason` you give. We record the suspension and its reason
      against their registration, naming your API key.
    - An archived end user cannot be suspended. The call answers 409.
    - `reasonType` says why: `nonPayment` emails the end user that their
      services are suspended for an unpaid balance, listing each overdue
      invoice; `other` sends no email.
    - The call answers 422 on `reasonType`, with the reason in the message,
      while the end user has a financial hardship arrangement, proposed or in
      place, that doesn't include a temporary suspension, or an open dispute
      on one of their invoices.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (SuspendEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SuspendEndUserResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
