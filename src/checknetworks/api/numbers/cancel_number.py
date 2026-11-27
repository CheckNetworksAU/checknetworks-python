from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.cancel_number_body import CancelNumberBody
from ...models.cancel_number_response_202 import CancelNumberResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    number: str,
    *,
    body: CancelNumberBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/numbers/{number}".format(number=quote(str(number), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CancelNumberResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = CancelNumberResponse202.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CancelNumberResponse202 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    number: str,
    *,
    client: AuthenticatedClient,
    body: CancelNumberBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CancelNumberResponse202 | Error]:
    """ Cancel a Phone Number

     >**Required Scope(s):** voice:delete

    Cancel (release) a phone number by specifying it in the path.

    The release runs shortly after the call. Until then `GET` shows the
    number as `releasing`; once it is done, `GET` answers `404` and the
    `number.released` webhook is sent.

    **What a release does.** When it runs, the number stops working and its
    billing stops, and an IPND disconnect record is sent for a number that
    is listed in the IPND. The number
    then cools off for 30 days, during which no one can order it, you
    included; after that it can be issued to anyone. **There is no undo in
    the API**: a number released by mistake is a request to Support, and
    once it has cooled off it may already be someone else's. If your end
    user is moving to another provider, have them port the number out
    instead.

    **Refusals.** Each answers `409` with `code` `conflict` and a `reason`,
    and the number stays yours, unchanged:
      - a number Check Networks has suspended: only Check Networks can lift
        the suspension, so contact Support;
      - a number a trunk presents as its default caller ID: change that
        trunk's default caller ID first (`PATCH /trunks/{username}`), then
        release the number.

    **A Res Line always has a number.** Releasing a Res Line's last number
    answers `409` with `code` `res_line_needs_number`, and `error.resLines`
    names the line. Send the request again with a `resLineResolutions` body
    holding a choice for it: give it a new number, move another of your
    numbers to it, suspend it or cancel it. The release and the choice are
    made together when the release runs; a line given a choice has its
    default caller ID moved off the number.

    The same checks run again when the release runs. If the number was
    suspended, or made a trunk's default caller ID, after the `202`, or the
    choice can no longer be made, the release is dropped: `GET` no longer
    shows it as `releasing`, and no `number.released` webhook is sent.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (CancelNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CancelNumberResponse202 | Error]
     """


    kwargs = _get_kwargs(
        number=number,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    number: str,
    *,
    client: AuthenticatedClient,
    body: CancelNumberBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CancelNumberResponse202 | Error | None:
    """ Cancel a Phone Number

     >**Required Scope(s):** voice:delete

    Cancel (release) a phone number by specifying it in the path.

    The release runs shortly after the call. Until then `GET` shows the
    number as `releasing`; once it is done, `GET` answers `404` and the
    `number.released` webhook is sent.

    **What a release does.** When it runs, the number stops working and its
    billing stops, and an IPND disconnect record is sent for a number that
    is listed in the IPND. The number
    then cools off for 30 days, during which no one can order it, you
    included; after that it can be issued to anyone. **There is no undo in
    the API**: a number released by mistake is a request to Support, and
    once it has cooled off it may already be someone else's. If your end
    user is moving to another provider, have them port the number out
    instead.

    **Refusals.** Each answers `409` with `code` `conflict` and a `reason`,
    and the number stays yours, unchanged:
      - a number Check Networks has suspended: only Check Networks can lift
        the suspension, so contact Support;
      - a number a trunk presents as its default caller ID: change that
        trunk's default caller ID first (`PATCH /trunks/{username}`), then
        release the number.

    **A Res Line always has a number.** Releasing a Res Line's last number
    answers `409` with `code` `res_line_needs_number`, and `error.resLines`
    names the line. Send the request again with a `resLineResolutions` body
    holding a choice for it: give it a new number, move another of your
    numbers to it, suspend it or cancel it. The release and the choice are
    made together when the release runs; a line given a choice has its
    default caller ID moved off the number.

    The same checks run again when the release runs. If the number was
    suspended, or made a trunk's default caller ID, after the `202`, or the
    choice can no longer be made, the release is dropped: `GET` no longer
    shows it as `releasing`, and no `number.released` webhook is sent.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (CancelNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CancelNumberResponse202 | Error
     """


    return sync_detailed(
        number=number,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    number: str,
    *,
    client: AuthenticatedClient,
    body: CancelNumberBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CancelNumberResponse202 | Error]:
    """ Cancel a Phone Number

     >**Required Scope(s):** voice:delete

    Cancel (release) a phone number by specifying it in the path.

    The release runs shortly after the call. Until then `GET` shows the
    number as `releasing`; once it is done, `GET` answers `404` and the
    `number.released` webhook is sent.

    **What a release does.** When it runs, the number stops working and its
    billing stops, and an IPND disconnect record is sent for a number that
    is listed in the IPND. The number
    then cools off for 30 days, during which no one can order it, you
    included; after that it can be issued to anyone. **There is no undo in
    the API**: a number released by mistake is a request to Support, and
    once it has cooled off it may already be someone else's. If your end
    user is moving to another provider, have them port the number out
    instead.

    **Refusals.** Each answers `409` with `code` `conflict` and a `reason`,
    and the number stays yours, unchanged:
      - a number Check Networks has suspended: only Check Networks can lift
        the suspension, so contact Support;
      - a number a trunk presents as its default caller ID: change that
        trunk's default caller ID first (`PATCH /trunks/{username}`), then
        release the number.

    **A Res Line always has a number.** Releasing a Res Line's last number
    answers `409` with `code` `res_line_needs_number`, and `error.resLines`
    names the line. Send the request again with a `resLineResolutions` body
    holding a choice for it: give it a new number, move another of your
    numbers to it, suspend it or cancel it. The release and the choice are
    made together when the release runs; a line given a choice has its
    default caller ID moved off the number.

    The same checks run again when the release runs. If the number was
    suspended, or made a trunk's default caller ID, after the `202`, or the
    choice can no longer be made, the release is dropped: `GET` no longer
    shows it as `releasing`, and no `number.released` webhook is sent.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (CancelNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CancelNumberResponse202 | Error]
     """


    kwargs = _get_kwargs(
        number=number,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    number: str,
    *,
    client: AuthenticatedClient,
    body: CancelNumberBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CancelNumberResponse202 | Error | None:
    """ Cancel a Phone Number

     >**Required Scope(s):** voice:delete

    Cancel (release) a phone number by specifying it in the path.

    The release runs shortly after the call. Until then `GET` shows the
    number as `releasing`; once it is done, `GET` answers `404` and the
    `number.released` webhook is sent.

    **What a release does.** When it runs, the number stops working and its
    billing stops, and an IPND disconnect record is sent for a number that
    is listed in the IPND. The number
    then cools off for 30 days, during which no one can order it, you
    included; after that it can be issued to anyone. **There is no undo in
    the API**: a number released by mistake is a request to Support, and
    once it has cooled off it may already be someone else's. If your end
    user is moving to another provider, have them port the number out
    instead.

    **Refusals.** Each answers `409` with `code` `conflict` and a `reason`,
    and the number stays yours, unchanged:
      - a number Check Networks has suspended: only Check Networks can lift
        the suspension, so contact Support;
      - a number a trunk presents as its default caller ID: change that
        trunk's default caller ID first (`PATCH /trunks/{username}`), then
        release the number.

    **A Res Line always has a number.** Releasing a Res Line's last number
    answers `409` with `code` `res_line_needs_number`, and `error.resLines`
    names the line. Send the request again with a `resLineResolutions` body
    holding a choice for it: give it a new number, move another of your
    numbers to it, suspend it or cancel it. The release and the choice are
    made together when the release runs; a line given a choice has its
    default caller ID moved off the number.

    The same checks run again when the release runs. If the number was
    suspended, or made a trunk's default caller ID, after the `202`, or the
    choice can no longer be made, the release is dropped: `GET` no longer
    shows it as `releasing`, and no `number.released` webhook is sent.

    Args:
        number (str):
        idempotency_key (str | Unset):
        body (CancelNumberBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CancelNumberResponse202 | Error
     """


    return (await asyncio_detailed(
        number=number,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
