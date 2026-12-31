from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_representative_body import CreateEndUserRepresentativeBody
from ...models.create_end_user_representative_response_201 import CreateEndUserRepresentativeResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: CreateEndUserRepresentativeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/representatives".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserRepresentativeResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUserRepresentativeResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserRepresentativeResponse201 | Error]:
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
    body: CreateEndUserRepresentativeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserRepresentativeResponse201 | Error]:
    """ Appoint a Representative for an End User

     >**Required Scope(s):** end-users:update

    Records someone the end user has authorised to act for them, or an
    advocate who speaks for them.

    An `authorised_representative` or `power_of_attorney` needs at least one
    area in `authorities` (`full` covers every area), the `authorityForm`
    you accepted, what you sighted in `evidenceNote`, and the
    `circumstances`. To hold the document itself, attach it in the portal.

    An `advocate` holds no authority, so send no `authorities`, and they
    can't have a login to the end user's portal. An email that already has a
    login or an open invite is refused.

    We email the end user what the person can do, and `endUserNotice` says
    what came of it. We audit the call, naming this key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserRepresentativeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserRepresentativeResponse201 | Error]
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
    body: CreateEndUserRepresentativeBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserRepresentativeResponse201 | Error | None:
    """ Appoint a Representative for an End User

     >**Required Scope(s):** end-users:update

    Records someone the end user has authorised to act for them, or an
    advocate who speaks for them.

    An `authorised_representative` or `power_of_attorney` needs at least one
    area in `authorities` (`full` covers every area), the `authorityForm`
    you accepted, what you sighted in `evidenceNote`, and the
    `circumstances`. To hold the document itself, attach it in the portal.

    An `advocate` holds no authority, so send no `authorities`, and they
    can't have a login to the end user's portal. An email that already has a
    login or an open invite is refused.

    We email the end user what the person can do, and `endUserNotice` says
    what came of it. We audit the call, naming this key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserRepresentativeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserRepresentativeResponse201 | Error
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
    body: CreateEndUserRepresentativeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserRepresentativeResponse201 | Error]:
    """ Appoint a Representative for an End User

     >**Required Scope(s):** end-users:update

    Records someone the end user has authorised to act for them, or an
    advocate who speaks for them.

    An `authorised_representative` or `power_of_attorney` needs at least one
    area in `authorities` (`full` covers every area), the `authorityForm`
    you accepted, what you sighted in `evidenceNote`, and the
    `circumstances`. To hold the document itself, attach it in the portal.

    An `advocate` holds no authority, so send no `authorities`, and they
    can't have a login to the end user's portal. An email that already has a
    login or an open invite is refused.

    We email the end user what the person can do, and `endUserNotice` says
    what came of it. We audit the call, naming this key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserRepresentativeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserRepresentativeResponse201 | Error]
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
    body: CreateEndUserRepresentativeBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserRepresentativeResponse201 | Error | None:
    """ Appoint a Representative for an End User

     >**Required Scope(s):** end-users:update

    Records someone the end user has authorised to act for them, or an
    advocate who speaks for them.

    An `authorised_representative` or `power_of_attorney` needs at least one
    area in `authorities` (`full` covers every area), the `authorityForm`
    you accepted, what you sighted in `evidenceNote`, and the
    `circumstances`. To hold the document itself, attach it in the portal.

    An `advocate` holds no authority, so send no `authorities`, and they
    can't have a login to the end user's portal. An email that already has a
    login or an open invite is refused.

    We email the end user what the person can do, and `endUserNotice` says
    what came of it. We audit the call, naming this key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserRepresentativeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserRepresentativeResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
