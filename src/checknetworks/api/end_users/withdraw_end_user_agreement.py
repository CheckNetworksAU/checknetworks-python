from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.withdraw_end_user_agreement_body import WithdrawEndUserAgreementBody
from ...models.withdraw_end_user_agreement_response_200 import WithdrawEndUserAgreementResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    agreement_id: UUID,
    *,
    body: WithdrawEndUserAgreementBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/agreements/{agreement_id}/withdraw".format(end_user=quote(str(end_user), safe=""),agreement_id=quote(str(agreement_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | WithdrawEndUserAgreementResponse200 | None:
    if response.status_code == 200:
        response_200 = WithdrawEndUserAgreementResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | WithdrawEndUserAgreementResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    agreement_id: UUID,
    *,
    client: AuthenticatedClient,
    body: WithdrawEndUserAgreementBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | WithdrawEndUserAgreementResponse200]:
    """ Withdraw an End User's Agreement

     >**Required Scope(s):** end-users:update

    Withdraws an agreement saved in error, such as one with the wrong
    person's file. We delete the record and its files for good, and it leaves
    the end user's portal at once. You keep its kind, when it was withdrawn,
    by whom and why, under `withdrawn` in
    `GET /end-users/{endUser}/agreements`.

    An agreement the end user made in their portal (`recordedVia` is
    `end_user`) stays on record: only the files you added are deleted. One
    with no files is refused. We audit the call, naming this key.

    Args:
        end_user (str):
        agreement_id (UUID):
        idempotency_key (str | Unset):
        body (WithdrawEndUserAgreementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WithdrawEndUserAgreementResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
agreement_id=agreement_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    agreement_id: UUID,
    *,
    client: AuthenticatedClient,
    body: WithdrawEndUserAgreementBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | WithdrawEndUserAgreementResponse200 | None:
    """ Withdraw an End User's Agreement

     >**Required Scope(s):** end-users:update

    Withdraws an agreement saved in error, such as one with the wrong
    person's file. We delete the record and its files for good, and it leaves
    the end user's portal at once. You keep its kind, when it was withdrawn,
    by whom and why, under `withdrawn` in
    `GET /end-users/{endUser}/agreements`.

    An agreement the end user made in their portal (`recordedVia` is
    `end_user`) stays on record: only the files you added are deleted. One
    with no files is refused. We audit the call, naming this key.

    Args:
        end_user (str):
        agreement_id (UUID):
        idempotency_key (str | Unset):
        body (WithdrawEndUserAgreementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WithdrawEndUserAgreementResponse200
     """


    return sync_detailed(
        end_user=end_user,
agreement_id=agreement_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    agreement_id: UUID,
    *,
    client: AuthenticatedClient,
    body: WithdrawEndUserAgreementBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | WithdrawEndUserAgreementResponse200]:
    """ Withdraw an End User's Agreement

     >**Required Scope(s):** end-users:update

    Withdraws an agreement saved in error, such as one with the wrong
    person's file. We delete the record and its files for good, and it leaves
    the end user's portal at once. You keep its kind, when it was withdrawn,
    by whom and why, under `withdrawn` in
    `GET /end-users/{endUser}/agreements`.

    An agreement the end user made in their portal (`recordedVia` is
    `end_user`) stays on record: only the files you added are deleted. One
    with no files is refused. We audit the call, naming this key.

    Args:
        end_user (str):
        agreement_id (UUID):
        idempotency_key (str | Unset):
        body (WithdrawEndUserAgreementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | WithdrawEndUserAgreementResponse200]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
agreement_id=agreement_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    agreement_id: UUID,
    *,
    client: AuthenticatedClient,
    body: WithdrawEndUserAgreementBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | WithdrawEndUserAgreementResponse200 | None:
    """ Withdraw an End User's Agreement

     >**Required Scope(s):** end-users:update

    Withdraws an agreement saved in error, such as one with the wrong
    person's file. We delete the record and its files for good, and it leaves
    the end user's portal at once. You keep its kind, when it was withdrawn,
    by whom and why, under `withdrawn` in
    `GET /end-users/{endUser}/agreements`.

    An agreement the end user made in their portal (`recordedVia` is
    `end_user`) stays on record: only the files you added are deleted. One
    with no files is refused. We audit the call, naming this key.

    Args:
        end_user (str):
        agreement_id (UUID):
        idempotency_key (str | Unset):
        body (WithdrawEndUserAgreementBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | WithdrawEndUserAgreementResponse200
     """


    return (await asyncio_detailed(
        end_user=end_user,
agreement_id=agreement_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
