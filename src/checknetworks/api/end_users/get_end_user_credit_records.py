from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_end_user_credit_records_response_200 import GetEndUserCreditRecordsResponse200
from typing import cast



def _get_kwargs(
    end_user: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/{end_user}/credit-records".format(end_user=quote(str(end_user), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetEndUserCreditRecordsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEndUserCreditRecordsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetEndUserCreditRecordsResponse200]:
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

) -> Response[Error | GetEndUserCreditRecordsResponse200]:
    """ Get an End User's Credit Records

     >**Required Scope(s):** credit-records:read

    Reads the end user's credit assessments, guarantors and security
    deposits, newest first. They hold what someone earns and a guarantor's
    contact details, so we audit each call, naming this key.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserCreditRecordsResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserCreditRecordsResponse200 | None:
    """ Get an End User's Credit Records

     >**Required Scope(s):** credit-records:read

    Reads the end user's credit assessments, guarantors and security
    deposits, newest first. They hold what someone earns and a guarantor's
    contact details, so we audit each call, naming this key.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserCreditRecordsResponse200
     """


    return sync_detailed(
        end_user=end_user,
client=client,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetEndUserCreditRecordsResponse200]:
    """ Get an End User's Credit Records

     >**Required Scope(s):** credit-records:read

    Reads the end user's credit assessments, guarantors and security
    deposits, newest first. They hold what someone earns and a guarantor's
    contact details, so we audit each call, naming this key.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetEndUserCreditRecordsResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetEndUserCreditRecordsResponse200 | None:
    """ Get an End User's Credit Records

     >**Required Scope(s):** credit-records:read

    Reads the end user's credit assessments, guarantors and security
    deposits, newest first. They hold what someone earns and a guarantor's
    contact details, so we audit each call, naming this key.

    Args:
        end_user (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetEndUserCreditRecordsResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,

    )).parsed
