from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_end_user_body import UpdateEndUserBody
from ...models.update_end_user_response_200 import UpdateEndUserResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: UpdateEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/end-users/{end_user}".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateEndUserResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateEndUserResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateEndUserResponse200]:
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
    body: UpdateEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserResponse200]:
    """ Update an End User

     >**Required Scope(s):** end-users:update

    Changes any of the end user's details. A field you leave out stays as
    it is. The rules are those of the End User form in the portal.

    - **Addresses**: this call refuses them with 422. Change them with
      `PATCH /end-users/{endUser}/addresses`. That call also updates the
      emergency services (IPND) record of their numbers.
    - **Masked contacts**: while a family violence safety record withholds
      the end user's contacts, a change to `email`, `phone`, `billingEmail` or
      any `altContact` or `billingContact` field is refused with 422.
    - **Archived** end users are not changed. The call answers 409. Restore
      them first.
    - **Time zone**: we cut their bills on `timezone`, and their portal
      shows times in it. A change applies from their next billing period.
      The period already open keeps the zone it started in. Null is your
      zone.
    - **Brand**: an end user with no brand can be given their first one,
      once. Their services and logins go with them, and they get that
      brand's welcome email. A second brand is refused with 422.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserResponse200]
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
    body: UpdateEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserResponse200 | None:
    """ Update an End User

     >**Required Scope(s):** end-users:update

    Changes any of the end user's details. A field you leave out stays as
    it is. The rules are those of the End User form in the portal.

    - **Addresses**: this call refuses them with 422. Change them with
      `PATCH /end-users/{endUser}/addresses`. That call also updates the
      emergency services (IPND) record of their numbers.
    - **Masked contacts**: while a family violence safety record withholds
      the end user's contacts, a change to `email`, `phone`, `billingEmail` or
      any `altContact` or `billingContact` field is refused with 422.
    - **Archived** end users are not changed. The call answers 409. Restore
      them first.
    - **Time zone**: we cut their bills on `timezone`, and their portal
      shows times in it. A change applies from their next billing period.
      The period already open keeps the zone it started in. Null is your
      zone.
    - **Brand**: an end user with no brand can be given their first one,
      once. Their services and logins go with them, and they get that
      brand's welcome email. A second brand is refused with 422.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserResponse200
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
    body: UpdateEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserResponse200]:
    """ Update an End User

     >**Required Scope(s):** end-users:update

    Changes any of the end user's details. A field you leave out stays as
    it is. The rules are those of the End User form in the portal.

    - **Addresses**: this call refuses them with 422. Change them with
      `PATCH /end-users/{endUser}/addresses`. That call also updates the
      emergency services (IPND) record of their numbers.
    - **Masked contacts**: while a family violence safety record withholds
      the end user's contacts, a change to `email`, `phone`, `billingEmail` or
      any `altContact` or `billingContact` field is refused with 422.
    - **Archived** end users are not changed. The call answers 409. Restore
      them first.
    - **Time zone**: we cut their bills on `timezone`, and their portal
      shows times in it. A change applies from their next billing period.
      The period already open keeps the zone it started in. Null is your
      zone.
    - **Brand**: an end user with no brand can be given their first one,
      once. Their services and logins go with them, and they get that
      brand's welcome email. A second brand is refused with 422.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserResponse200]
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
    body: UpdateEndUserBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserResponse200 | None:
    """ Update an End User

     >**Required Scope(s):** end-users:update

    Changes any of the end user's details. A field you leave out stays as
    it is. The rules are those of the End User form in the portal.

    - **Addresses**: this call refuses them with 422. Change them with
      `PATCH /end-users/{endUser}/addresses`. That call also updates the
      emergency services (IPND) record of their numbers.
    - **Masked contacts**: while a family violence safety record withholds
      the end user's contacts, a change to `email`, `phone`, `billingEmail` or
      any `altContact` or `billingContact` field is refused with 422.
    - **Archived** end users are not changed. The call answers 409. Restore
      them first.
    - **Time zone**: we cut their bills on `timezone`, and their portal
      shows times in it. A change applies from their next billing period.
      The period already open keeps the zone it started in. Null is your
      zone.
    - **Brand**: an end user with no brand can be given their first one,
      once. Their services and logins go with them, and they get that
      brand's welcome email. A second brand is refused with 422.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
