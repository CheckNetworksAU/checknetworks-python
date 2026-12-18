from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_account_notice_recipients_response_200 import GetAccountNoticeRecipientsResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/notice-recipients",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetAccountNoticeRecipientsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountNoticeRecipientsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetAccountNoticeRecipientsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetAccountNoticeRecipientsResponse200]:
    """ Get Account Notice Recipients

     >**Required Scope(s):** account:read

    Who we email about each notice across your account. A trunk, residential
    line, data service, transit service or end user can have addresses of
    its own as well: every level that has them hears the notice, each
    address once. With none set anywhere, we email your technical contact,
    else your primary, else your billing contact.

    The data and transit notices (`outage`, `serviceDegradation`,
    `orderActionRequired`, `carrierCease`, `ontUpgrade`,
    `connectionProblems`, `serviceOffline` and `transitDown`) also go to the
    users of your account who turned the notice on. For those, the fallback
    contact is emailed only when no user is opted in and no address is set,
    and never for `connectionProblems`, which only goes to those who asked.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountNoticeRecipientsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | GetAccountNoticeRecipientsResponse200 | None:
    """ Get Account Notice Recipients

     >**Required Scope(s):** account:read

    Who we email about each notice across your account. A trunk, residential
    line, data service, transit service or end user can have addresses of
    its own as well: every level that has them hears the notice, each
    address once. With none set anywhere, we email your technical contact,
    else your primary, else your billing contact.

    The data and transit notices (`outage`, `serviceDegradation`,
    `orderActionRequired`, `carrierCease`, `ontUpgrade`,
    `connectionProblems`, `serviceOffline` and `transitDown`) also go to the
    users of your account who turned the notice on. For those, the fallback
    contact is emailed only when no user is opted in and no address is set,
    and never for `connectionProblems`, which only goes to those who asked.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountNoticeRecipientsResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetAccountNoticeRecipientsResponse200]:
    """ Get Account Notice Recipients

     >**Required Scope(s):** account:read

    Who we email about each notice across your account. A trunk, residential
    line, data service, transit service or end user can have addresses of
    its own as well: every level that has them hears the notice, each
    address once. With none set anywhere, we email your technical contact,
    else your primary, else your billing contact.

    The data and transit notices (`outage`, `serviceDegradation`,
    `orderActionRequired`, `carrierCease`, `ontUpgrade`,
    `connectionProblems`, `serviceOffline` and `transitDown`) also go to the
    users of your account who turned the notice on. For those, the fallback
    contact is emailed only when no user is opted in and no address is set,
    and never for `connectionProblems`, which only goes to those who asked.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAccountNoticeRecipientsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | GetAccountNoticeRecipientsResponse200 | None:
    """ Get Account Notice Recipients

     >**Required Scope(s):** account:read

    Who we email about each notice across your account. A trunk, residential
    line, data service, transit service or end user can have addresses of
    its own as well: every level that has them hears the notice, each
    address once. With none set anywhere, we email your technical contact,
    else your primary, else your billing contact.

    The data and transit notices (`outage`, `serviceDegradation`,
    `orderActionRequired`, `carrierCease`, `ontUpgrade`,
    `connectionProblems`, `serviceOffline` and `transitDown`) also go to the
    users of your account who turned the notice on. For those, the fallback
    contact is emailed only when no user is opted in and no address is set,
    and never for `connectionProblems`, which only goes to those who asked.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAccountNoticeRecipientsResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
