from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.credit_end_user_dispute_body import CreditEndUserDisputeBody
from ...models.credit_end_user_dispute_response_202 import CreditEndUserDisputeResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    dispute_id: str,
    *,
    body: CreditEndUserDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/disputes/{dispute_id}/credit".format(dispute_id=quote(str(dispute_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreditEndUserDisputeResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = CreditEndUserDisputeResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreditEndUserDisputeResponse202 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dispute_id: str,
    *,
    client: AuthenticatedClient,
    body: CreditEndUserDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreditEndUserDisputeResponse202 | Error]:
    """ Credit and Resolve an End-User Dispute

     >**Required Scope(s):** retail-cases:update

    Use this when the end user was right. We issue a credit note for
    `amount` against their invoice, and the dispute is resolved. `amount` can
    be up to the amount disputed.

    The decision runs on our side, and the call answers 202. `resolution`
    shows the outcome and the credit note. A resolved dispute, or one with a
    decision already in progress, answers 409. 503 means billing could not
    be reached.

    **Your obligations.** A decision made through the API carries the same
    obligations as one made in the portal, and you are responsible for
    meeting them. We email the end user the decision. It is the API key's
    own decision, and the audit log names the key.

    Args:
        dispute_id (str):
        idempotency_key (str | Unset):
        body (CreditEndUserDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreditEndUserDisputeResponse202 | Error]
     """


    kwargs = _get_kwargs(
        dispute_id=dispute_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    dispute_id: str,
    *,
    client: AuthenticatedClient,
    body: CreditEndUserDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> CreditEndUserDisputeResponse202 | Error | None:
    """ Credit and Resolve an End-User Dispute

     >**Required Scope(s):** retail-cases:update

    Use this when the end user was right. We issue a credit note for
    `amount` against their invoice, and the dispute is resolved. `amount` can
    be up to the amount disputed.

    The decision runs on our side, and the call answers 202. `resolution`
    shows the outcome and the credit note. A resolved dispute, or one with a
    decision already in progress, answers 409. 503 means billing could not
    be reached.

    **Your obligations.** A decision made through the API carries the same
    obligations as one made in the portal, and you are responsible for
    meeting them. We email the end user the decision. It is the API key's
    own decision, and the audit log names the key.

    Args:
        dispute_id (str):
        idempotency_key (str | Unset):
        body (CreditEndUserDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreditEndUserDisputeResponse202 | Error
     """


    return sync_detailed(
        dispute_id=dispute_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    dispute_id: str,
    *,
    client: AuthenticatedClient,
    body: CreditEndUserDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreditEndUserDisputeResponse202 | Error]:
    """ Credit and Resolve an End-User Dispute

     >**Required Scope(s):** retail-cases:update

    Use this when the end user was right. We issue a credit note for
    `amount` against their invoice, and the dispute is resolved. `amount` can
    be up to the amount disputed.

    The decision runs on our side, and the call answers 202. `resolution`
    shows the outcome and the credit note. A resolved dispute, or one with a
    decision already in progress, answers 409. 503 means billing could not
    be reached.

    **Your obligations.** A decision made through the API carries the same
    obligations as one made in the portal, and you are responsible for
    meeting them. We email the end user the decision. It is the API key's
    own decision, and the audit log names the key.

    Args:
        dispute_id (str):
        idempotency_key (str | Unset):
        body (CreditEndUserDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreditEndUserDisputeResponse202 | Error]
     """


    kwargs = _get_kwargs(
        dispute_id=dispute_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    dispute_id: str,
    *,
    client: AuthenticatedClient,
    body: CreditEndUserDisputeBody,
    idempotency_key: str | Unset = UNSET,

) -> CreditEndUserDisputeResponse202 | Error | None:
    """ Credit and Resolve an End-User Dispute

     >**Required Scope(s):** retail-cases:update

    Use this when the end user was right. We issue a credit note for
    `amount` against their invoice, and the dispute is resolved. `amount` can
    be up to the amount disputed.

    The decision runs on our side, and the call answers 202. `resolution`
    shows the outcome and the credit note. A resolved dispute, or one with a
    decision already in progress, answers 409. 503 means billing could not
    be reached.

    **Your obligations.** A decision made through the API carries the same
    obligations as one made in the portal, and you are responsible for
    meeting them. We email the end user the decision. It is the API key's
    own decision, and the audit log names the key.

    Args:
        dispute_id (str):
        idempotency_key (str | Unset):
        body (CreditEndUserDisputeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreditEndUserDisputeResponse202 | Error
     """


    return (await asyncio_detailed(
        dispute_id=dispute_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
