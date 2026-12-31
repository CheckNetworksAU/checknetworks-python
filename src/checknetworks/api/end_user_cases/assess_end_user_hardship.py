from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.assess_end_user_hardship_body import AssessEndUserHardshipBody
from ...models.assess_end_user_hardship_response_200 import AssessEndUserHardshipResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    end_user: str,
    case_id: UUID,
    *,
    body: AssessEndUserHardshipBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/hardship/{case_id}/assess".format(end_user=quote(str(end_user), safe=""),case_id=quote(str(case_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AssessEndUserHardshipResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = AssessEndUserHardshipResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AssessEndUserHardshipResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AssessEndUserHardshipBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AssessEndUserHardshipResponse200 | Error]:
    """ Assess a Hardship Application

     >**Required Scope(s):** retail-cases:update

    Records the outcome of an application under assessment. Send `decision`
    as `approve` with the terms you offer. The case becomes `offered`, and we
    send the end user the offer to accept or decline. It becomes `active`
    only when they accept. Send `decline` with a `reason` to close it. We
    tell the end user the outcome and the reason. A case that is not under
    assessment answers 409.

    An offer lapses after 10 business days with no answer, and we remind the
    end user after 5. A declined or lapsed offer puts the case back to
    `proposed` with a new `assessmentDueAt`.

    **Your obligations.** An assessment made through the API carries the
    same obligations under the Telecommunications (Financial Hardship)
    Industry Standard 2024 as one made in the portal. You are responsible
    for meeting them. We record it as the API key's own decision, with no
    user.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (AssessEndUserHardshipBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssessEndUserHardshipResponse200 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
case_id=case_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AssessEndUserHardshipBody,
    idempotency_key: str | Unset = UNSET,

) -> AssessEndUserHardshipResponse200 | Error | None:
    """ Assess a Hardship Application

     >**Required Scope(s):** retail-cases:update

    Records the outcome of an application under assessment. Send `decision`
    as `approve` with the terms you offer. The case becomes `offered`, and we
    send the end user the offer to accept or decline. It becomes `active`
    only when they accept. Send `decline` with a `reason` to close it. We
    tell the end user the outcome and the reason. A case that is not under
    assessment answers 409.

    An offer lapses after 10 business days with no answer, and we remind the
    end user after 5. A declined or lapsed offer puts the case back to
    `proposed` with a new `assessmentDueAt`.

    **Your obligations.** An assessment made through the API carries the
    same obligations under the Telecommunications (Financial Hardship)
    Industry Standard 2024 as one made in the portal. You are responsible
    for meeting them. We record it as the API key's own decision, with no
    user.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (AssessEndUserHardshipBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssessEndUserHardshipResponse200 | Error
     """


    return sync_detailed(
        end_user=end_user,
case_id=case_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AssessEndUserHardshipBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[AssessEndUserHardshipResponse200 | Error]:
    """ Assess a Hardship Application

     >**Required Scope(s):** retail-cases:update

    Records the outcome of an application under assessment. Send `decision`
    as `approve` with the terms you offer. The case becomes `offered`, and we
    send the end user the offer to accept or decline. It becomes `active`
    only when they accept. Send `decline` with a `reason` to close it. We
    tell the end user the outcome and the reason. A case that is not under
    assessment answers 409.

    An offer lapses after 10 business days with no answer, and we remind the
    end user after 5. A declined or lapsed offer puts the case back to
    `proposed` with a new `assessmentDueAt`.

    **Your obligations.** An assessment made through the API carries the
    same obligations under the Telecommunications (Financial Hardship)
    Industry Standard 2024 as one made in the portal. You are responsible
    for meeting them. We record it as the API key's own decision, with no
    user.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (AssessEndUserHardshipBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AssessEndUserHardshipResponse200 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
case_id=case_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    end_user: str,
    case_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AssessEndUserHardshipBody,
    idempotency_key: str | Unset = UNSET,

) -> AssessEndUserHardshipResponse200 | Error | None:
    """ Assess a Hardship Application

     >**Required Scope(s):** retail-cases:update

    Records the outcome of an application under assessment. Send `decision`
    as `approve` with the terms you offer. The case becomes `offered`, and we
    send the end user the offer to accept or decline. It becomes `active`
    only when they accept. Send `decline` with a `reason` to close it. We
    tell the end user the outcome and the reason. A case that is not under
    assessment answers 409.

    An offer lapses after 10 business days with no answer, and we remind the
    end user after 5. A declined or lapsed offer puts the case back to
    `proposed` with a new `assessmentDueAt`.

    **Your obligations.** An assessment made through the API carries the
    same obligations under the Telecommunications (Financial Hardship)
    Industry Standard 2024 as one made in the portal. You are responsible
    for meeting them. We record it as the API key's own decision, with no
    user.

    Args:
        end_user (str):
        case_id (UUID):
        idempotency_key (str | Unset):
        body (AssessEndUserHardshipBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AssessEndUserHardshipResponse200 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
case_id=case_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
