from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_data_service_notice_recipients_response_200 import GetDataServiceNoticeRecipientsResponse200
from typing import cast



def _get_kwargs(
    ref: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data/services/{ref}/notice-recipients".format(ref=quote(str(ref), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetDataServiceNoticeRecipientsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDataServiceNoticeRecipientsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetDataServiceNoticeRecipientsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataServiceNoticeRecipientsResponse200]:
    """ Get Data Service Notice Recipients

     >**Required Scope(s):** data:read

    Who we email about notices for this data service, as well as anyone set
    for its end user and for your account. A data service can set
    `outage`, `serviceDegradation`, `orderActionRequired`, `carrierCease`,
    `ontUpgrade` and `serviceOffline`.

    These addresses are added to the users of your account who turned the
    notice on. With no user opted in and no address set anywhere, we email
    your technical contact, else your primary, else your billing contact.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceNoticeRecipientsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataServiceNoticeRecipientsResponse200 | None:
    """ Get Data Service Notice Recipients

     >**Required Scope(s):** data:read

    Who we email about notices for this data service, as well as anyone set
    for its end user and for your account. A data service can set
    `outage`, `serviceDegradation`, `orderActionRequired`, `carrierCease`,
    `ontUpgrade` and `serviceOffline`.

    These addresses are added to the users of your account who turned the
    notice on. With no user opted in and no address set anywhere, we email
    your technical contact, else your primary, else your billing contact.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceNoticeRecipientsResponse200
     """


    return sync_detailed(
        ref=ref,
client=client,

    ).parsed

async def asyncio_detailed(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetDataServiceNoticeRecipientsResponse200]:
    """ Get Data Service Notice Recipients

     >**Required Scope(s):** data:read

    Who we email about notices for this data service, as well as anyone set
    for its end user and for your account. A data service can set
    `outage`, `serviceDegradation`, `orderActionRequired`, `carrierCease`,
    `ontUpgrade` and `serviceOffline`.

    These addresses are added to the users of your account who turned the
    notice on. With no user opted in and no address set anywhere, we email
    your technical contact, else your primary, else your billing contact.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetDataServiceNoticeRecipientsResponse200]
     """


    kwargs = _get_kwargs(
        ref=ref,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    ref: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetDataServiceNoticeRecipientsResponse200 | None:
    """ Get Data Service Notice Recipients

     >**Required Scope(s):** data:read

    Who we email about notices for this data service, as well as anyone set
    for its end user and for your account. A data service can set
    `outage`, `serviceDegradation`, `orderActionRequired`, `carrierCease`,
    `ontUpgrade` and `serviceOffline`.

    These addresses are added to the users of your account who turned the
    notice on. With no user opted in and no address set anywhere, we email
    your technical contact, else your primary, else your billing contact.

    Args:
        ref (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetDataServiceNoticeRecipientsResponse200
     """


    return (await asyncio_detailed(
        ref=ref,
client=client,

    )).parsed
