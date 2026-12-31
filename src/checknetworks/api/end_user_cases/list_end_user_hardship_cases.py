from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_end_user_hardship_cases_response_200 import ListEndUserHardshipCasesResponse200
from ...models.list_end_user_hardship_cases_status import check_list_end_user_hardship_cases_status
from ...models.list_end_user_hardship_cases_status import ListEndUserHardshipCasesStatus
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    end_user: str | Unset = UNSET,
    status: ListEndUserHardshipCasesStatus | Unset = UNSET,
    assessment_due_before: datetime.date | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["endUser"] = end_user

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_assessment_due_before: str | Unset = UNSET
    if not isinstance(assessment_due_before, Unset):
        json_assessment_due_before = assessment_due_before.isoformat()
    params["assessmentDueBefore"] = json_assessment_due_before

    params["page"] = page

    params["perPage"] = per_page

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/end-users/hardship",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListEndUserHardshipCasesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListEndUserHardshipCasesResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListEndUserHardshipCasesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,
    status: ListEndUserHardshipCasesStatus | Unset = UNSET,
    assessment_due_before: datetime.date | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListEndUserHardshipCasesResponse200]:
    """ List Hardship Cases

     >**Required Scope(s):** retail-cases:read

    Lists your end users' financial hardship cases, newest first.
    `assessmentDueBefore` lists the applications still to assess whose
    deadline falls on or before that day.

    **Your obligations.** A hardship case read or decided through the API
    carries the same obligations under the Telecommunications (Financial
    Hardship) Industry Standard 2024 as one in the portal. You are the end
    user's supplier, and you are responsible for meeting them. They cover
    the deadlines, the options you offer, and the notices.

    Args:
        end_user (str | Unset):
        status (ListEndUserHardshipCasesStatus | Unset):
        assessment_due_before (datetime.date | Unset):
        page (int | Unset):
        per_page (int | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEndUserHardshipCasesResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
status=status,
assessment_due_before=assessment_due_before,
page=page,
per_page=per_page,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,
    status: ListEndUserHardshipCasesStatus | Unset = UNSET,
    assessment_due_before: datetime.date | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListEndUserHardshipCasesResponse200 | None:
    """ List Hardship Cases

     >**Required Scope(s):** retail-cases:read

    Lists your end users' financial hardship cases, newest first.
    `assessmentDueBefore` lists the applications still to assess whose
    deadline falls on or before that day.

    **Your obligations.** A hardship case read or decided through the API
    carries the same obligations under the Telecommunications (Financial
    Hardship) Industry Standard 2024 as one in the portal. You are the end
    user's supplier, and you are responsible for meeting them. They cover
    the deadlines, the options you offer, and the notices.

    Args:
        end_user (str | Unset):
        status (ListEndUserHardshipCasesStatus | Unset):
        assessment_due_before (datetime.date | Unset):
        page (int | Unset):
        per_page (int | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEndUserHardshipCasesResponse200
     """


    return sync_detailed(
        client=client,
end_user=end_user,
status=status,
assessment_due_before=assessment_due_before,
page=page,
per_page=per_page,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,
    status: ListEndUserHardshipCasesStatus | Unset = UNSET,
    assessment_due_before: datetime.date | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Response[Error | ListEndUserHardshipCasesResponse200]:
    """ List Hardship Cases

     >**Required Scope(s):** retail-cases:read

    Lists your end users' financial hardship cases, newest first.
    `assessmentDueBefore` lists the applications still to assess whose
    deadline falls on or before that day.

    **Your obligations.** A hardship case read or decided through the API
    carries the same obligations under the Telecommunications (Financial
    Hardship) Industry Standard 2024 as one in the portal. You are the end
    user's supplier, and you are responsible for meeting them. They cover
    the deadlines, the options you offer, and the notices.

    Args:
        end_user (str | Unset):
        status (ListEndUserHardshipCasesStatus | Unset):
        assessment_due_before (datetime.date | Unset):
        page (int | Unset):
        per_page (int | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListEndUserHardshipCasesResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
status=status,
assessment_due_before=assessment_due_before,
page=page,
per_page=per_page,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    end_user: str | Unset = UNSET,
    status: ListEndUserHardshipCasesStatus | Unset = UNSET,
    assessment_due_before: datetime.date | Unset = UNSET,
    page: int | Unset = UNSET,
    per_page: int | Unset = UNSET,
    brand: str | Unset = UNSET,

) -> Error | ListEndUserHardshipCasesResponse200 | None:
    """ List Hardship Cases

     >**Required Scope(s):** retail-cases:read

    Lists your end users' financial hardship cases, newest first.
    `assessmentDueBefore` lists the applications still to assess whose
    deadline falls on or before that day.

    **Your obligations.** A hardship case read or decided through the API
    carries the same obligations under the Telecommunications (Financial
    Hardship) Industry Standard 2024 as one in the portal. You are the end
    user's supplier, and you are responsible for meeting them. They cover
    the deadlines, the options you offer, and the notices.

    Args:
        end_user (str | Unset):
        status (ListEndUserHardshipCasesStatus | Unset):
        assessment_due_before (datetime.date | Unset):
        page (int | Unset):
        per_page (int | Unset):
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListEndUserHardshipCasesResponse200
     """


    return (await asyncio_detailed(
        client=client,
end_user=end_user,
status=status,
assessment_due_before=assessment_due_before,
page=page,
per_page=per_page,
brand=brand,

    )).parsed
