from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.reveal_end_user_safety_record_safe_contacts_response_200 import RevealEndUserSafetyRecordSafeContactsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    record_id: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/safety-records/{record_id}/safe-contacts/reveal".format(end_user=quote(str(end_user), safe=""),record_id=quote(str(record_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RevealEndUserSafetyRecordSafeContactsResponse200 | None:
    if response.status_code == 200:
        response_200 = RevealEndUserSafetyRecordSafeContactsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RevealEndUserSafetyRecordSafeContactsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    record_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RevealEndUserSafetyRecordSafeContactsResponse200]:
    """ Reveal a Safety Record's Safe Contacts

     >**Required Scope(s):** safety:read

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Returns the safe number, safe email and safe postal address that every
    read of the safety record masks. We audit every call as a reveal of the
    end user's contacts. The audit names this key, the record and the
    contacts shown, never their values, whether or not any is recorded. A
    closed record's safe contacts are revealed too, because we keep the
    record until its retention date. Ask for them only when you need them
    for the call in front of you.

    Args:
        end_user (str):
        record_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RevealEndUserSafetyRecordSafeContactsResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
record_id=record_id,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    record_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RevealEndUserSafetyRecordSafeContactsResponse200 | None:
    """ Reveal a Safety Record's Safe Contacts

     >**Required Scope(s):** safety:read

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Returns the safe number, safe email and safe postal address that every
    read of the safety record masks. We audit every call as a reveal of the
    end user's contacts. The audit names this key, the record and the
    contacts shown, never their values, whether or not any is recorded. A
    closed record's safe contacts are revealed too, because we keep the
    record until its retention date. Ask for them only when you need them
    for the call in front of you.

    Args:
        end_user (str):
        record_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RevealEndUserSafetyRecordSafeContactsResponse200
     """


    return sync_detailed(
        end_user=end_user,
record_id=record_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    record_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | RevealEndUserSafetyRecordSafeContactsResponse200]:
    """ Reveal a Safety Record's Safe Contacts

     >**Required Scope(s):** safety:read

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Returns the safe number, safe email and safe postal address that every
    read of the safety record masks. We audit every call as a reveal of the
    end user's contacts. The audit names this key, the record and the
    contacts shown, never their values, whether or not any is recorded. A
    closed record's safe contacts are revealed too, because we keep the
    record until its retention date. Ask for them only when you need them
    for the call in front of you.

    Args:
        end_user (str):
        record_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RevealEndUserSafetyRecordSafeContactsResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
record_id=record_id,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    record_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | RevealEndUserSafetyRecordSafeContactsResponse200 | None:
    """ Reveal a Safety Record's Safe Contacts

     >**Required Scope(s):** safety:read

    **Legal obligations attach to this endpoint.** Read the End users safety
    help page before you use it.

    Returns the safe number, safe email and safe postal address that every
    read of the safety record masks. We audit every call as a reveal of the
    end user's contacts. The audit names this key, the record and the
    contacts shown, never their values, whether or not any is recorded. A
    closed record's safe contacts are revealed too, because we keep the
    record until its retention date. Ask for them only when you need them
    for the call in front of you.

    Args:
        end_user (str):
        record_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RevealEndUserSafetyRecordSafeContactsResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
record_id=record_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
