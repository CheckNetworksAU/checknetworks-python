from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_trunk_source_restrictions_body import SetTrunkSourceRestrictionsBody
from ...models.set_trunk_source_restrictions_response_200 import SetTrunkSourceRestrictionsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    body: SetTrunkSourceRestrictionsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/trunks/{username}/source-restrictions".format(username=quote(str(username), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SetTrunkSourceRestrictionsResponse200 | None:
    if response.status_code == 200:
        response_200 = SetTrunkSourceRestrictionsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SetTrunkSourceRestrictionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    body: SetTrunkSourceRestrictionsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetTrunkSourceRestrictionsResponse200]:
    """ Set Trunk Source Restrictions

     >**Required Scope(s):** voice:update

    Replaces both lists. Send both every time; empty lists lift every
    restriction you set. The change reaches the SBC on its next policy reload
    and is recorded in the trunk's history, with the entries it removed.

    Entries Check Networks added (for example to stop fraud) are returned in
    the lists but are not yours to remove: a replace keeps them, so they are
    still in the lists it returns. Contact support about one.

    Addresses must be public: private, CGNAT and reserved ranges are refused.
    A refused entry answers 422 naming the entry and its place in the list
    (for example `cidrs.1` or `countries.0`); nothing is changed.

    So a typo cannot lock you out, a `cidrs` list that is not empty and does
    not hold the address this request came from answers 422 on `cidrs`,
    naming the address, and nothing is changed. A source in an allowed
    country is still accepted, but the check does not look the country up.
    Send `confirmLockout: true` to save the list anyway. Empty lists always go
    through.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (SetTrunkSourceRestrictionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetTrunkSourceRestrictionsResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,
    body: SetTrunkSourceRestrictionsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetTrunkSourceRestrictionsResponse200 | None:
    """ Set Trunk Source Restrictions

     >**Required Scope(s):** voice:update

    Replaces both lists. Send both every time; empty lists lift every
    restriction you set. The change reaches the SBC on its next policy reload
    and is recorded in the trunk's history, with the entries it removed.

    Entries Check Networks added (for example to stop fraud) are returned in
    the lists but are not yours to remove: a replace keeps them, so they are
    still in the lists it returns. Contact support about one.

    Addresses must be public: private, CGNAT and reserved ranges are refused.
    A refused entry answers 422 naming the entry and its place in the list
    (for example `cidrs.1` or `countries.0`); nothing is changed.

    So a typo cannot lock you out, a `cidrs` list that is not empty and does
    not hold the address this request came from answers 422 on `cidrs`,
    naming the address, and nothing is changed. A source in an allowed
    country is still accepted, but the check does not look the country up.
    Send `confirmLockout: true` to save the list anyway. Empty lists always go
    through.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (SetTrunkSourceRestrictionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetTrunkSourceRestrictionsResponse200
     """


    return sync_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    body: SetTrunkSourceRestrictionsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetTrunkSourceRestrictionsResponse200]:
    """ Set Trunk Source Restrictions

     >**Required Scope(s):** voice:update

    Replaces both lists. Send both every time; empty lists lift every
    restriction you set. The change reaches the SBC on its next policy reload
    and is recorded in the trunk's history, with the entries it removed.

    Entries Check Networks added (for example to stop fraud) are returned in
    the lists but are not yours to remove: a replace keeps them, so they are
    still in the lists it returns. Contact support about one.

    Addresses must be public: private, CGNAT and reserved ranges are refused.
    A refused entry answers 422 naming the entry and its place in the list
    (for example `cidrs.1` or `countries.0`); nothing is changed.

    So a typo cannot lock you out, a `cidrs` list that is not empty and does
    not hold the address this request came from answers 422 on `cidrs`,
    naming the address, and nothing is changed. A source in an allowed
    country is still accepted, but the check does not look the country up.
    Send `confirmLockout: true` to save the list anyway. Empty lists always go
    through.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (SetTrunkSourceRestrictionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetTrunkSourceRestrictionsResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,
    body: SetTrunkSourceRestrictionsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetTrunkSourceRestrictionsResponse200 | None:
    """ Set Trunk Source Restrictions

     >**Required Scope(s):** voice:update

    Replaces both lists. Send both every time; empty lists lift every
    restriction you set. The change reaches the SBC on its next policy reload
    and is recorded in the trunk's history, with the entries it removed.

    Entries Check Networks added (for example to stop fraud) are returned in
    the lists but are not yours to remove: a replace keeps them, so they are
    still in the lists it returns. Contact support about one.

    Addresses must be public: private, CGNAT and reserved ranges are refused.
    A refused entry answers 422 naming the entry and its place in the list
    (for example `cidrs.1` or `countries.0`); nothing is changed.

    So a typo cannot lock you out, a `cidrs` list that is not empty and does
    not hold the address this request came from answers 422 on `cidrs`,
    naming the address, and nothing is changed. A source in an allowed
    country is still accepted, but the check does not look the country up.
    Send `confirmLockout: true` to save the list anyway. Empty lists always go
    through.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (SetTrunkSourceRestrictionsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetTrunkSourceRestrictionsResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
