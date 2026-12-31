from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_end_user_addresses_body import UpdateEndUserAddressesBody
from ...models.update_end_user_addresses_response_200 import UpdateEndUserAddressesResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: UpdateEndUserAddressesBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/end-users/{end_user}/addresses".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateEndUserAddressesResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateEndUserAddressesResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateEndUserAddressesResponse200]:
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
    body: UpdateEndUserAddressesBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserAddressesResponse200]:
    """ Change an End User's Addresses

     >**Required Scope(s):** end-users:update

    Changes the end user's service address, billing address, or both. The
    end user can do the same on their Profile page in the end-user portal.
    This is the only call that changes an end user's addresses.

    The service address is also the address we give emergency services for
    the end user's numbers. This is their IPND record. When the service
    address moves, `ipnd` says what happened to that record.

    - `applied`: you picked the address from `GET /addresses/search` and
      sent its `gnafId`. We are updating the record.
    - `referred`: you typed the address in, so we cannot carry it into the
      record. Confirm the end user's emergency address yourself.
    - `unchanged`: the service address did not move. A billing-only change
      never touches the record.

    A new service address can put an Australian geographic number of the end
    user's outside its area. The call then answers `422` on
    `outOfAreaAcknowledged` until you send it as `true`. On their Profile
    page the end user reads the notice and ticks it themselves.

    While a family violence safety record withholds the end user's
    contacts, we make the change but do not return the addresses. An
    archived end user is not changed. The call answers 409.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserAddressesBody): Send at least one of the address fields. A field you
            leave out stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserAddressesResponse200]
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
    body: UpdateEndUserAddressesBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserAddressesResponse200 | None:
    """ Change an End User's Addresses

     >**Required Scope(s):** end-users:update

    Changes the end user's service address, billing address, or both. The
    end user can do the same on their Profile page in the end-user portal.
    This is the only call that changes an end user's addresses.

    The service address is also the address we give emergency services for
    the end user's numbers. This is their IPND record. When the service
    address moves, `ipnd` says what happened to that record.

    - `applied`: you picked the address from `GET /addresses/search` and
      sent its `gnafId`. We are updating the record.
    - `referred`: you typed the address in, so we cannot carry it into the
      record. Confirm the end user's emergency address yourself.
    - `unchanged`: the service address did not move. A billing-only change
      never touches the record.

    A new service address can put an Australian geographic number of the end
    user's outside its area. The call then answers `422` on
    `outOfAreaAcknowledged` until you send it as `true`. On their Profile
    page the end user reads the notice and ticks it themselves.

    While a family violence safety record withholds the end user's
    contacts, we make the change but do not return the addresses. An
    archived end user is not changed. The call answers 409.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserAddressesBody): Send at least one of the address fields. A field you
            leave out stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserAddressesResponse200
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
    body: UpdateEndUserAddressesBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateEndUserAddressesResponse200]:
    """ Change an End User's Addresses

     >**Required Scope(s):** end-users:update

    Changes the end user's service address, billing address, or both. The
    end user can do the same on their Profile page in the end-user portal.
    This is the only call that changes an end user's addresses.

    The service address is also the address we give emergency services for
    the end user's numbers. This is their IPND record. When the service
    address moves, `ipnd` says what happened to that record.

    - `applied`: you picked the address from `GET /addresses/search` and
      sent its `gnafId`. We are updating the record.
    - `referred`: you typed the address in, so we cannot carry it into the
      record. Confirm the end user's emergency address yourself.
    - `unchanged`: the service address did not move. A billing-only change
      never touches the record.

    A new service address can put an Australian geographic number of the end
    user's outside its area. The call then answers `422` on
    `outOfAreaAcknowledged` until you send it as `true`. On their Profile
    page the end user reads the notice and ticks it themselves.

    While a family violence safety record withholds the end user's
    contacts, we make the change but do not return the addresses. An
    archived end user is not changed. The call answers 409.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserAddressesBody): Send at least one of the address fields. A field you
            leave out stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateEndUserAddressesResponse200]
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
    body: UpdateEndUserAddressesBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateEndUserAddressesResponse200 | None:
    """ Change an End User's Addresses

     >**Required Scope(s):** end-users:update

    Changes the end user's service address, billing address, or both. The
    end user can do the same on their Profile page in the end-user portal.
    This is the only call that changes an end user's addresses.

    The service address is also the address we give emergency services for
    the end user's numbers. This is their IPND record. When the service
    address moves, `ipnd` says what happened to that record.

    - `applied`: you picked the address from `GET /addresses/search` and
      sent its `gnafId`. We are updating the record.
    - `referred`: you typed the address in, so we cannot carry it into the
      record. Confirm the end user's emergency address yourself.
    - `unchanged`: the service address did not move. A billing-only change
      never touches the record.

    A new service address can put an Australian geographic number of the end
    user's outside its area. The call then answers `422` on
    `outOfAreaAcknowledged` until you send it as `true`. On their Profile
    page the end user reads the notice and ticks it themselves.

    While a family violence safety record withholds the end user's
    contacts, we make the change but do not return the addresses. An
    archived end user is not changed. The call answers 409.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (UpdateEndUserAddressesBody): Send at least one of the address fields. A field you
            leave out stays as it is.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateEndUserAddressesResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
