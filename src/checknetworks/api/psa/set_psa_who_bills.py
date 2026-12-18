from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_psa_who_bills_body import SetPsaWhoBillsBody
from ...models.set_psa_who_bills_response_200 import SetPsaWhoBillsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: SetPsaWhoBillsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/integrations/psa/who-bills",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetPsaWhoBillsResponse200 | None:
    if response.status_code == 200:
        response_200 = SetPsaWhoBillsResponse200.from_dict(response.json())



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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetPsaWhoBillsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SetPsaWhoBillsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetPsaWhoBillsResponse200]:
    """ Set Who Bills

     >**Required Scope(s):** integrations:update

    Chooses who invoices your end users linked to a company in your PSA.
    End users not linked are billed by us either way.

      - `psa`: your PSA invoices them. Each bill run sends their charges to
        your PSA for it to put on its own invoice, and we issue them no
        invoice of ours. Nothing of ours is delivered to them, and no
        reminder or autopay chases them; payments, disputes and any partner
        commission are handled in your PSA. A credit, such as for a service
        stopped part way through a month already charged, goes as a negative
        line on the next charges. Their invoice delivery is turned off, and
        put back when you choose `us` again or unlink them.
      - `us`: we invoice and deliver as usual, and your PSA gets a copy.

    The choice applies from the next bill run. Charges already sent, and
    invoices already issued, stay as they were: nothing is billed twice.

    Switching from `psa` to `us` answers `422` on `whoBills` while your PSA
    has charges to bill that we haven't sent it: a charges push waiting or
    failed (see List PSA Pushes), or an end user's bill held for your
    approval, which still goes to your PSA when released. The message says
    what is outstanding. Retry the failed pushes and release or re-run the
    held bills, then switch.

    It answers `409` while no PSA is connected.

    Args:
        idempotency_key (str | Unset):
        body (SetPsaWhoBillsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetPsaWhoBillsResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: SetPsaWhoBillsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetPsaWhoBillsResponse200 | None:
    """ Set Who Bills

     >**Required Scope(s):** integrations:update

    Chooses who invoices your end users linked to a company in your PSA.
    End users not linked are billed by us either way.

      - `psa`: your PSA invoices them. Each bill run sends their charges to
        your PSA for it to put on its own invoice, and we issue them no
        invoice of ours. Nothing of ours is delivered to them, and no
        reminder or autopay chases them; payments, disputes and any partner
        commission are handled in your PSA. A credit, such as for a service
        stopped part way through a month already charged, goes as a negative
        line on the next charges. Their invoice delivery is turned off, and
        put back when you choose `us` again or unlink them.
      - `us`: we invoice and deliver as usual, and your PSA gets a copy.

    The choice applies from the next bill run. Charges already sent, and
    invoices already issued, stay as they were: nothing is billed twice.

    Switching from `psa` to `us` answers `422` on `whoBills` while your PSA
    has charges to bill that we haven't sent it: a charges push waiting or
    failed (see List PSA Pushes), or an end user's bill held for your
    approval, which still goes to your PSA when released. The message says
    what is outstanding. Retry the failed pushes and release or re-run the
    held bills, then switch.

    It answers `409` while no PSA is connected.

    Args:
        idempotency_key (str | Unset):
        body (SetPsaWhoBillsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetPsaWhoBillsResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SetPsaWhoBillsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetPsaWhoBillsResponse200]:
    """ Set Who Bills

     >**Required Scope(s):** integrations:update

    Chooses who invoices your end users linked to a company in your PSA.
    End users not linked are billed by us either way.

      - `psa`: your PSA invoices them. Each bill run sends their charges to
        your PSA for it to put on its own invoice, and we issue them no
        invoice of ours. Nothing of ours is delivered to them, and no
        reminder or autopay chases them; payments, disputes and any partner
        commission are handled in your PSA. A credit, such as for a service
        stopped part way through a month already charged, goes as a negative
        line on the next charges. Their invoice delivery is turned off, and
        put back when you choose `us` again or unlink them.
      - `us`: we invoice and deliver as usual, and your PSA gets a copy.

    The choice applies from the next bill run. Charges already sent, and
    invoices already issued, stay as they were: nothing is billed twice.

    Switching from `psa` to `us` answers `422` on `whoBills` while your PSA
    has charges to bill that we haven't sent it: a charges push waiting or
    failed (see List PSA Pushes), or an end user's bill held for your
    approval, which still goes to your PSA when released. The message says
    what is outstanding. Retry the failed pushes and release or re-run the
    held bills, then switch.

    It answers `409` while no PSA is connected.

    Args:
        idempotency_key (str | Unset):
        body (SetPsaWhoBillsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetPsaWhoBillsResponse200]
     """


    kwargs = _get_kwargs(
        body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SetPsaWhoBillsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetPsaWhoBillsResponse200 | None:
    """ Set Who Bills

     >**Required Scope(s):** integrations:update

    Chooses who invoices your end users linked to a company in your PSA.
    End users not linked are billed by us either way.

      - `psa`: your PSA invoices them. Each bill run sends their charges to
        your PSA for it to put on its own invoice, and we issue them no
        invoice of ours. Nothing of ours is delivered to them, and no
        reminder or autopay chases them; payments, disputes and any partner
        commission are handled in your PSA. A credit, such as for a service
        stopped part way through a month already charged, goes as a negative
        line on the next charges. Their invoice delivery is turned off, and
        put back when you choose `us` again or unlink them.
      - `us`: we invoice and deliver as usual, and your PSA gets a copy.

    The choice applies from the next bill run. Charges already sent, and
    invoices already issued, stay as they were: nothing is billed twice.

    Switching from `psa` to `us` answers `422` on `whoBills` while your PSA
    has charges to bill that we haven't sent it: a charges push waiting or
    failed (see List PSA Pushes), or an end user's bill held for your
    approval, which still goes to your PSA when released. The message says
    what is outstanding. Retry the failed pushes and release or re-run the
    held bills, then switch.

    It answers `409` while no PSA is connected.

    Args:
        idempotency_key (str | Unset):
        body (SetPsaWhoBillsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetPsaWhoBillsResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
