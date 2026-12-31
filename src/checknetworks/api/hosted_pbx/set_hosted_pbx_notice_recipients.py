from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.notice_recipients_update import NoticeRecipientsUpdate
from ...models.set_hosted_pbx_notice_recipients_response_200 import SetHostedPbxNoticeRecipientsResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    uuid: UUID,
    *,
    body: NoticeRecipientsUpdate,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/hosted-pbxs/{uuid}/notice-recipients".format(uuid=quote(str(uuid), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetHostedPbxNoticeRecipientsResponse200 | None:
    if response.status_code == 200:
        response_200 = SetHostedPbxNoticeRecipientsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetHostedPbxNoticeRecipientsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: NoticeRecipientsUpdate,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetHostedPbxNoticeRecipientsResponse200]:
    """ Set Hosted PBX Notice Recipients (Not available yet)

     >**Required Scope(s):** voice:update

    **Not available yet.** Hosted PBX is not on sale, so this answers `404`.

    Replaces the PBX's addresses for one notice type. Send an empty `emails`
    to clear them. At most 10. A type a PBX can't set is `422`.

    Args:
        uuid (UUID):
        idempotency_key (str | Unset):
        body (NoticeRecipientsUpdate): One notice type's addresses at this level, replacing those
            set. An empty list clears them. Example: {'noticeType': 'emergencyCall', 'emails':
            ['noc@example.com']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetHostedPbxNoticeRecipientsResponse200]
     """


    kwargs = _get_kwargs(
        uuid=uuid,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: NoticeRecipientsUpdate,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetHostedPbxNoticeRecipientsResponse200 | None:
    """ Set Hosted PBX Notice Recipients (Not available yet)

     >**Required Scope(s):** voice:update

    **Not available yet.** Hosted PBX is not on sale, so this answers `404`.

    Replaces the PBX's addresses for one notice type. Send an empty `emails`
    to clear them. At most 10. A type a PBX can't set is `422`.

    Args:
        uuid (UUID):
        idempotency_key (str | Unset):
        body (NoticeRecipientsUpdate): One notice type's addresses at this level, replacing those
            set. An empty list clears them. Example: {'noticeType': 'emergencyCall', 'emails':
            ['noc@example.com']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetHostedPbxNoticeRecipientsResponse200
     """


    return sync_detailed(
        uuid=uuid,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: NoticeRecipientsUpdate,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetHostedPbxNoticeRecipientsResponse200]:
    """ Set Hosted PBX Notice Recipients (Not available yet)

     >**Required Scope(s):** voice:update

    **Not available yet.** Hosted PBX is not on sale, so this answers `404`.

    Replaces the PBX's addresses for one notice type. Send an empty `emails`
    to clear them. At most 10. A type a PBX can't set is `422`.

    Args:
        uuid (UUID):
        idempotency_key (str | Unset):
        body (NoticeRecipientsUpdate): One notice type's addresses at this level, replacing those
            set. An empty list clears them. Example: {'noticeType': 'emergencyCall', 'emails':
            ['noc@example.com']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetHostedPbxNoticeRecipientsResponse200]
     """


    kwargs = _get_kwargs(
        uuid=uuid,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: NoticeRecipientsUpdate,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetHostedPbxNoticeRecipientsResponse200 | None:
    """ Set Hosted PBX Notice Recipients (Not available yet)

     >**Required Scope(s):** voice:update

    **Not available yet.** Hosted PBX is not on sale, so this answers `404`.

    Replaces the PBX's addresses for one notice type. Send an empty `emails`
    to clear them. At most 10. A type a PBX can't set is `422`.

    Args:
        uuid (UUID):
        idempotency_key (str | Unset):
        body (NoticeRecipientsUpdate): One notice type's addresses at this level, replacing those
            set. An empty list clears them. Example: {'noticeType': 'emergencyCall', 'emails':
            ['noc@example.com']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetHostedPbxNoticeRecipientsResponse200
     """


    return (await asyncio_detailed(
        uuid=uuid,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
