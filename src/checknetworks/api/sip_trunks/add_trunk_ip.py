from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_trunk_ip_body import AddTrunkIpBody
from ...models.add_trunk_ip_response_201 import AddTrunkIpResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    body: AddTrunkIpBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/trunks/{username}/ips".format(username=quote(str(username), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddTrunkIpResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddTrunkIpResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddTrunkIpResponse201 | Error]:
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
    body: AddTrunkIpBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddTrunkIpResponse201 | Error]:
    """ Add Trunk IP ACL Entry

     >**Required Scope(s):** voice:create

    Adds a new IP address, CIDR range or host name to a trunk's IP ACL. Calls
    from an address on the list are accepted without registration.

    A **host name**, such as `pbx.example.com`, is resolved now and again on
    its DNS TTL. It allows the public addresses it resolves to. We store it
    lower-cased and list it with `type: host`. It must be a full name with a
    dot. A host name already on another trunk is refused.

    An address must meet all of these:

    - **An IPv4 host or a range no wider than `/24`**, which is 256
      addresses. Or **a single IPv6 host** (`/128`). IPv6 ranges are refused.
      We store and return a bare address as `/32` or `/128`.
    - **Public.** Private, CGNAT (`100.64.0.0/10`) and reserved ranges are
      refused.
    - **Not on any other trunk**, yours or another account's. A source
      address identifies the trunk a call belongs to, so ranges cannot
      overlap. If an address has moved to you, contact support.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (AddTrunkIpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddTrunkIpResponse201 | Error]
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
    body: AddTrunkIpBody,
    idempotency_key: str | Unset = UNSET,

) -> AddTrunkIpResponse201 | Error | None:
    """ Add Trunk IP ACL Entry

     >**Required Scope(s):** voice:create

    Adds a new IP address, CIDR range or host name to a trunk's IP ACL. Calls
    from an address on the list are accepted without registration.

    A **host name**, such as `pbx.example.com`, is resolved now and again on
    its DNS TTL. It allows the public addresses it resolves to. We store it
    lower-cased and list it with `type: host`. It must be a full name with a
    dot. A host name already on another trunk is refused.

    An address must meet all of these:

    - **An IPv4 host or a range no wider than `/24`**, which is 256
      addresses. Or **a single IPv6 host** (`/128`). IPv6 ranges are refused.
      We store and return a bare address as `/32` or `/128`.
    - **Public.** Private, CGNAT (`100.64.0.0/10`) and reserved ranges are
      refused.
    - **Not on any other trunk**, yours or another account's. A source
      address identifies the trunk a call belongs to, so ranges cannot
      overlap. If an address has moved to you, contact support.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (AddTrunkIpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddTrunkIpResponse201 | Error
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
    body: AddTrunkIpBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddTrunkIpResponse201 | Error]:
    """ Add Trunk IP ACL Entry

     >**Required Scope(s):** voice:create

    Adds a new IP address, CIDR range or host name to a trunk's IP ACL. Calls
    from an address on the list are accepted without registration.

    A **host name**, such as `pbx.example.com`, is resolved now and again on
    its DNS TTL. It allows the public addresses it resolves to. We store it
    lower-cased and list it with `type: host`. It must be a full name with a
    dot. A host name already on another trunk is refused.

    An address must meet all of these:

    - **An IPv4 host or a range no wider than `/24`**, which is 256
      addresses. Or **a single IPv6 host** (`/128`). IPv6 ranges are refused.
      We store and return a bare address as `/32` or `/128`.
    - **Public.** Private, CGNAT (`100.64.0.0/10`) and reserved ranges are
      refused.
    - **Not on any other trunk**, yours or another account's. A source
      address identifies the trunk a call belongs to, so ranges cannot
      overlap. If an address has moved to you, contact support.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (AddTrunkIpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddTrunkIpResponse201 | Error]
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
    body: AddTrunkIpBody,
    idempotency_key: str | Unset = UNSET,

) -> AddTrunkIpResponse201 | Error | None:
    """ Add Trunk IP ACL Entry

     >**Required Scope(s):** voice:create

    Adds a new IP address, CIDR range or host name to a trunk's IP ACL. Calls
    from an address on the list are accepted without registration.

    A **host name**, such as `pbx.example.com`, is resolved now and again on
    its DNS TTL. It allows the public addresses it resolves to. We store it
    lower-cased and list it with `type: host`. It must be a full name with a
    dot. A host name already on another trunk is refused.

    An address must meet all of these:

    - **An IPv4 host or a range no wider than `/24`**, which is 256
      addresses. Or **a single IPv6 host** (`/128`). IPv6 ranges are refused.
      We store and return a bare address as `/32` or `/128`.
    - **Public.** Private, CGNAT (`100.64.0.0/10`) and reserved ranges are
      refused.
    - **Not on any other trunk**, yours or another account's. A source
      address identifies the trunk a call belongs to, so ranges cannot
      overlap. If an address has moved to you, contact support.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (AddTrunkIpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddTrunkIpResponse201 | Error
     """


    return (await asyncio_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
