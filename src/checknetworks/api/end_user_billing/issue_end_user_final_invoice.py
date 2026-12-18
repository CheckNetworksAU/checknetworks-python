from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.issue_end_user_final_invoice_response_200 import IssueEndUserFinalInvoiceResponse200
from ...models.issue_end_user_final_invoice_response_201 import IssueEndUserFinalInvoiceResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/invoices/final".format(end_user=quote(str(end_user), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | IssueEndUserFinalInvoiceResponse200 | IssueEndUserFinalInvoiceResponse201 | None:
    if response.status_code == 200:
        response_200 = IssueEndUserFinalInvoiceResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = IssueEndUserFinalInvoiceResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | IssueEndUserFinalInvoiceResponse200 | IssueEndUserFinalInvoiceResponse201]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | IssueEndUserFinalInvoiceResponse200 | IssueEndUserFinalInvoiceResponse201]:
    """ Issue an End User's Final Invoice

     >**Required Scope(s):** retail:create

    Bills the end user for everything since their last invoice, up to the
    end of their last service or charge. It issues the invoice and emails
    it now. The monthly bill run skips them from then on. You cannot undo
    it. Correct it with a credit note.

    It answers 201 with the invoice. The invoice `status` is `held` when
    part of it had no price. Release or rerun a held invoice under
    `/end-users/invoice-approvals`.

    The call answers 422 when the invoice cannot be issued yet. The error
    carries `reasons`, as the check above does, and `earliestIssueDate`. 503
    means billing could not be reached, so retry. It is the API key's own
    decision, and the audit log names the key.

    When the last invoice already billed everything through the last end
    date, we make no invoice. We mark the end user finally invoiced through
    that date, and we refuse usage after it from then on. The answer is a
    200 with `code` `already_billed_through_end` and a `message` saying so.

    When your PSA bills the end user, we make no invoice either. The final
    charges go to your PSA for it to invoice. The answer is a 200 with
    `code` `sent_to_psa` and a `message` naming the reference they were sent
    under.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | IssueEndUserFinalInvoiceResponse200 | IssueEndUserFinalInvoiceResponse201]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | IssueEndUserFinalInvoiceResponse200 | IssueEndUserFinalInvoiceResponse201 | None:
    """ Issue an End User's Final Invoice

     >**Required Scope(s):** retail:create

    Bills the end user for everything since their last invoice, up to the
    end of their last service or charge. It issues the invoice and emails
    it now. The monthly bill run skips them from then on. You cannot undo
    it. Correct it with a credit note.

    It answers 201 with the invoice. The invoice `status` is `held` when
    part of it had no price. Release or rerun a held invoice under
    `/end-users/invoice-approvals`.

    The call answers 422 when the invoice cannot be issued yet. The error
    carries `reasons`, as the check above does, and `earliestIssueDate`. 503
    means billing could not be reached, so retry. It is the API key's own
    decision, and the audit log names the key.

    When the last invoice already billed everything through the last end
    date, we make no invoice. We mark the end user finally invoiced through
    that date, and we refuse usage after it from then on. The answer is a
    200 with `code` `already_billed_through_end` and a `message` saying so.

    When your PSA bills the end user, we make no invoice either. The final
    charges go to your PSA for it to invoice. The answer is a 200 with
    `code` `sent_to_psa` and a `message` naming the reference they were sent
    under.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | IssueEndUserFinalInvoiceResponse200 | IssueEndUserFinalInvoiceResponse201
     """


    return sync_detailed(
        end_user=end_user,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | IssueEndUserFinalInvoiceResponse200 | IssueEndUserFinalInvoiceResponse201]:
    """ Issue an End User's Final Invoice

     >**Required Scope(s):** retail:create

    Bills the end user for everything since their last invoice, up to the
    end of their last service or charge. It issues the invoice and emails
    it now. The monthly bill run skips them from then on. You cannot undo
    it. Correct it with a credit note.

    It answers 201 with the invoice. The invoice `status` is `held` when
    part of it had no price. Release or rerun a held invoice under
    `/end-users/invoice-approvals`.

    The call answers 422 when the invoice cannot be issued yet. The error
    carries `reasons`, as the check above does, and `earliestIssueDate`. 503
    means billing could not be reached, so retry. It is the API key's own
    decision, and the audit log names the key.

    When the last invoice already billed everything through the last end
    date, we make no invoice. We mark the end user finally invoiced through
    that date, and we refuse usage after it from then on. The answer is a
    200 with `code` `already_billed_through_end` and a `message` saying so.

    When your PSA bills the end user, we make no invoice either. The final
    charges go to your PSA for it to invoice. The answer is a 200 with
    `code` `sent_to_psa` and a `message` naming the reference they were sent
    under.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | IssueEndUserFinalInvoiceResponse200 | IssueEndUserFinalInvoiceResponse201]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | IssueEndUserFinalInvoiceResponse200 | IssueEndUserFinalInvoiceResponse201 | None:
    """ Issue an End User's Final Invoice

     >**Required Scope(s):** retail:create

    Bills the end user for everything since their last invoice, up to the
    end of their last service or charge. It issues the invoice and emails
    it now. The monthly bill run skips them from then on. You cannot undo
    it. Correct it with a credit note.

    It answers 201 with the invoice. The invoice `status` is `held` when
    part of it had no price. Release or rerun a held invoice under
    `/end-users/invoice-approvals`.

    The call answers 422 when the invoice cannot be issued yet. The error
    carries `reasons`, as the check above does, and `earliestIssueDate`. 503
    means billing could not be reached, so retry. It is the API key's own
    decision, and the audit log names the key.

    When the last invoice already billed everything through the last end
    date, we make no invoice. We mark the end user finally invoiced through
    that date, and we refuse usage after it from then on. The answer is a
    200 with `code` `already_billed_through_end` and a `message` saying so.

    When your PSA bills the end user, we make no invoice either. The final
    charges go to your PSA for it to invoice. The answer is a 200 with
    `code` `sent_to_psa` and a `message` naming the reference they were sent
    under.

    Args:
        end_user (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | IssueEndUserFinalInvoiceResponse200 | IssueEndUserFinalInvoiceResponse201
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
idempotency_key=idempotency_key,

    )).parsed
