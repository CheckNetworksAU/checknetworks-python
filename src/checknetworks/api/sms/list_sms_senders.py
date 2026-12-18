from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_sms_senders_response_200 import ListSmsSendersResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["externalRef"] = external_ref

    params["endUser"] = end_user


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/sms/senders",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListSmsSendersResponse200 | None:
    if response.status_code == 200:
        response_200 = ListSmsSendersResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListSmsSendersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Response[Error | ListSmsSendersResponse200]:
    """ List SMS Senders

     >**Required Scope(s):** sms-senders:read

    Returns every sender your account has asked for or holds, with its status.
    It is the portal's **Approved Senders** list. Numbers you hold with us are
    approved automatically and appear here too.

    A key limited to one end user lists only that end user's senders. Those
    are the senders they asked for and the mobile numbers they hold.

    Filter by `endUser` for the same list for one of your end users, or by
    `externalRef` for the request holding your own reference. A declined
    request carries our team's reason in `declineReason`. A declined request,
    a sender revoked on a notice from the ACMA and a blocked sender carry
    why in `reason`.

    Args:
        external_ref (str | Unset):
        end_user (str | Unset):  Example: 100042.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSmsSendersResponse200]
     """


    kwargs = _get_kwargs(
        external_ref=external_ref,
end_user=end_user,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Error | ListSmsSendersResponse200 | None:
    """ List SMS Senders

     >**Required Scope(s):** sms-senders:read

    Returns every sender your account has asked for or holds, with its status.
    It is the portal's **Approved Senders** list. Numbers you hold with us are
    approved automatically and appear here too.

    A key limited to one end user lists only that end user's senders. Those
    are the senders they asked for and the mobile numbers they hold.

    Filter by `endUser` for the same list for one of your end users, or by
    `externalRef` for the request holding your own reference. A declined
    request carries our team's reason in `declineReason`. A declined request,
    a sender revoked on a notice from the ACMA and a blocked sender carry
    why in `reason`.

    Args:
        external_ref (str | Unset):
        end_user (str | Unset):  Example: 100042.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSmsSendersResponse200
     """


    return sync_detailed(
        client=client,
external_ref=external_ref,
end_user=end_user,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Response[Error | ListSmsSendersResponse200]:
    """ List SMS Senders

     >**Required Scope(s):** sms-senders:read

    Returns every sender your account has asked for or holds, with its status.
    It is the portal's **Approved Senders** list. Numbers you hold with us are
    approved automatically and appear here too.

    A key limited to one end user lists only that end user's senders. Those
    are the senders they asked for and the mobile numbers they hold.

    Filter by `endUser` for the same list for one of your end users, or by
    `externalRef` for the request holding your own reference. A declined
    request carries our team's reason in `declineReason`. A declined request,
    a sender revoked on a notice from the ACMA and a blocked sender carry
    why in `reason`.

    Args:
        external_ref (str | Unset):
        end_user (str | Unset):  Example: 100042.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListSmsSendersResponse200]
     """


    kwargs = _get_kwargs(
        external_ref=external_ref,
end_user=end_user,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    external_ref: str | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Error | ListSmsSendersResponse200 | None:
    """ List SMS Senders

     >**Required Scope(s):** sms-senders:read

    Returns every sender your account has asked for or holds, with its status.
    It is the portal's **Approved Senders** list. Numbers you hold with us are
    approved automatically and appear here too.

    A key limited to one end user lists only that end user's senders. Those
    are the senders they asked for and the mobile numbers they hold.

    Filter by `endUser` for the same list for one of your end users, or by
    `externalRef` for the request holding your own reference. A declined
    request carries our team's reason in `declineReason`. A declined request,
    a sender revoked on a notice from the ACMA and a blocked sender carry
    why in `reason`.

    Args:
        external_ref (str | Unset):
        end_user (str | Unset):  Example: 100042.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListSmsSendersResponse200
     """


    return (await asyncio_detailed(
        client=client,
external_ref=external_ref,
end_user=end_user,

    )).parsed
