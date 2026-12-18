from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_sftp_source_address_body import AddSftpSourceAddressBody
from ...models.add_sftp_source_address_response_201 import AddSftpSourceAddressResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: AddSftpSourceAddressBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sftp/source-addresses",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddSftpSourceAddressResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddSftpSourceAddressResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddSftpSourceAddressResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: AddSftpSourceAddressBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddSftpSourceAddressResponse201 | Error]:
    """ Add SFTP Source Address

     >**Required Scope(s):** account:create

    Adds an address your SFTP logins may connect from. It needs no approval
    from us. Our firewall applies the list every 15 minutes, so the address
    is `pending` until the next apply, given in `appliesBy`, then `live`.

    An address must meet all of these, or the request is `422` on
    `ipAddress` saying why:

    - **An IPv4 address, or a prefix no wider than `/24`**, which is 256
      addresses. A prefix must start on its boundary, such as
      `203.0.113.0/24`. We store a single address as `/32`. IPv6 is refused.
    - **Public.** Private, CGNAT (`100.64.0.0/10`) and reserved ranges are
      refused, and so are our own ranges.
    - **Not already on your list**, and not covering a blocked address.
    - **At most 10 addresses** on the account, blocked ones included.

    We block an address when our SFTP server sees misuse from it: repeated
    failed logins, or a login as another account's user. A blocked address
    is taken off the firewall and stays on your list, off the firewall, until
    our staff unblock it. You cannot remove it yourself. Contact support to
    ask.

    Args:
        idempotency_key (str | Unset):
        body (AddSftpSourceAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddSftpSourceAddressResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: AddSftpSourceAddressBody,
    idempotency_key: str | Unset = UNSET,

) -> AddSftpSourceAddressResponse201 | Error | None:
    """ Add SFTP Source Address

     >**Required Scope(s):** account:create

    Adds an address your SFTP logins may connect from. It needs no approval
    from us. Our firewall applies the list every 15 minutes, so the address
    is `pending` until the next apply, given in `appliesBy`, then `live`.

    An address must meet all of these, or the request is `422` on
    `ipAddress` saying why:

    - **An IPv4 address, or a prefix no wider than `/24`**, which is 256
      addresses. A prefix must start on its boundary, such as
      `203.0.113.0/24`. We store a single address as `/32`. IPv6 is refused.
    - **Public.** Private, CGNAT (`100.64.0.0/10`) and reserved ranges are
      refused, and so are our own ranges.
    - **Not already on your list**, and not covering a blocked address.
    - **At most 10 addresses** on the account, blocked ones included.

    We block an address when our SFTP server sees misuse from it: repeated
    failed logins, or a login as another account's user. A blocked address
    is taken off the firewall and stays on your list, off the firewall, until
    our staff unblock it. You cannot remove it yourself. Contact support to
    ask.

    Args:
        idempotency_key (str | Unset):
        body (AddSftpSourceAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddSftpSourceAddressResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: AddSftpSourceAddressBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddSftpSourceAddressResponse201 | Error]:
    """ Add SFTP Source Address

     >**Required Scope(s):** account:create

    Adds an address your SFTP logins may connect from. It needs no approval
    from us. Our firewall applies the list every 15 minutes, so the address
    is `pending` until the next apply, given in `appliesBy`, then `live`.

    An address must meet all of these, or the request is `422` on
    `ipAddress` saying why:

    - **An IPv4 address, or a prefix no wider than `/24`**, which is 256
      addresses. A prefix must start on its boundary, such as
      `203.0.113.0/24`. We store a single address as `/32`. IPv6 is refused.
    - **Public.** Private, CGNAT (`100.64.0.0/10`) and reserved ranges are
      refused, and so are our own ranges.
    - **Not already on your list**, and not covering a blocked address.
    - **At most 10 addresses** on the account, blocked ones included.

    We block an address when our SFTP server sees misuse from it: repeated
    failed logins, or a login as another account's user. A blocked address
    is taken off the firewall and stays on your list, off the firewall, until
    our staff unblock it. You cannot remove it yourself. Contact support to
    ask.

    Args:
        idempotency_key (str | Unset):
        body (AddSftpSourceAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddSftpSourceAddressResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: AddSftpSourceAddressBody,
    idempotency_key: str | Unset = UNSET,

) -> AddSftpSourceAddressResponse201 | Error | None:
    """ Add SFTP Source Address

     >**Required Scope(s):** account:create

    Adds an address your SFTP logins may connect from. It needs no approval
    from us. Our firewall applies the list every 15 minutes, so the address
    is `pending` until the next apply, given in `appliesBy`, then `live`.

    An address must meet all of these, or the request is `422` on
    `ipAddress` saying why:

    - **An IPv4 address, or a prefix no wider than `/24`**, which is 256
      addresses. A prefix must start on its boundary, such as
      `203.0.113.0/24`. We store a single address as `/32`. IPv6 is refused.
    - **Public.** Private, CGNAT (`100.64.0.0/10`) and reserved ranges are
      refused, and so are our own ranges.
    - **Not already on your list**, and not covering a blocked address.
    - **At most 10 addresses** on the account, blocked ones included.

    We block an address when our SFTP server sees misuse from it: repeated
    failed logins, or a login as another account's user. A blocked address
    is taken off the firewall and stays on your list, off the firewall, until
    our staff unblock it. You cannot remove it yourself. Contact support to
    ask.

    Args:
        idempotency_key (str | Unset):
        body (AddSftpSourceAddressBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddSftpSourceAddressResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
