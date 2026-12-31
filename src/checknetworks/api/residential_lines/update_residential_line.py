from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_residential_line_body import UpdateResidentialLineBody
from ...models.update_residential_line_response_200 import UpdateResidentialLineResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    body: UpdateResidentialLineBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/residential-lines/{username}".format(username=quote(str(username), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateResidentialLineResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateResidentialLineResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateResidentialLineResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    body: UpdateResidentialLineBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateResidentialLineResponse200]:
    """ Change a Residential Line

     >**Required Scope(s):** voice:update

    Moves an active line to the other plan, from today. The old plan is
    billed up to today: when this month was already charged, your next
    invoice credits its unused days. The new plan is charged pro rata for the
    rest of the month. The answer's `planChange` gives each charge and credit,
    as `GET /residential-lines/{username}/plan-change-preview` gives them
    before you send it. A line that is not active is a 422. So is a change
    onto the plan it is already on.

    It also sets your own `externalRef` and `metadata` on the line, with or
    without a plan. A reference another of your trunks or lines holds is a
    422.

    `endUser` gives the line to one of your end users, by its number, as
    Assign End User on the portal's line page does. The line then shows in
    that end user's portal, and its calls go on their bills. `null` takes the
    line back, so it is your own again. Leave `endUser` out to keep it as it
    is. An unknown or archived end user is a 422, and so is one whose retail
    plan has no price for the line. This is a link on our side only: nothing
    changes on the line itself.

    `name`, `forcePrivateCli` and `defaultState` change the line as its
    portal page does.

    `number` makes another of your numbers the line's number. We move it onto
    the line and send its calls there, and it becomes the line's
    `defaultCallerId`. A line's caller ID is always the number on the line,
    so `defaultCallerId` cannot be sent: it is a 422. The number must be one
    of your active numbers, not on another residential line, and not a 13 or
    1300 number. A spare number with no emergency address takes the address
    of the line's current number. The number the line had leaves the line in
    the same change. It goes back to your spare numbers, routed to
    Disconnected. It is still yours and still billed, with its emergency
    address. Release it when you no longer need it.

    `safetyReason: true` changes the line's number for a safety reason:
    domestic or family violence, or life-threatening or unwelcome
    communications. No charge is raised for the change, and you must not
    charge your end user for it. With `number`, that number takes over now.
    Without it, we order a new one of the same type and area, at the same
    emergency address, and it takes over once it is allocated. A 13, 1300 or
    1800 is replaced by a geographic number in the area of its emergency
    address. So is a geographic number when we have no other in its own area.
    When we have none ready, we get one, at no charge. If we can't, the order
    fails, the line keeps its number and our team is asked to find one. The
    number the line had is released once the new one takes over: its billing
    stops, and it is held for 12 months. This cannot be undone. The answer's `safetyNumberChange`
    says how far it has got, and names the order to read when there is one. A
    line with no number is a 422, and so is one with a new number already on
    order this way.

    `recordingEnabled` orders or cancels call recording on the line, as on a
    trunk: the same monthly charge and the same acknowledgement.

    A line we have cancelled reads as `cancelled`, and this answers 422.

    A request that sends none of these is a 422. When one part is refused,
    nothing changes.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateResidentialLineBody): `plan` is required unless the request sends another of
            these fields.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateResidentialLineResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,
    body: UpdateResidentialLineBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateResidentialLineResponse200 | None:
    """ Change a Residential Line

     >**Required Scope(s):** voice:update

    Moves an active line to the other plan, from today. The old plan is
    billed up to today: when this month was already charged, your next
    invoice credits its unused days. The new plan is charged pro rata for the
    rest of the month. The answer's `planChange` gives each charge and credit,
    as `GET /residential-lines/{username}/plan-change-preview` gives them
    before you send it. A line that is not active is a 422. So is a change
    onto the plan it is already on.

    It also sets your own `externalRef` and `metadata` on the line, with or
    without a plan. A reference another of your trunks or lines holds is a
    422.

    `endUser` gives the line to one of your end users, by its number, as
    Assign End User on the portal's line page does. The line then shows in
    that end user's portal, and its calls go on their bills. `null` takes the
    line back, so it is your own again. Leave `endUser` out to keep it as it
    is. An unknown or archived end user is a 422, and so is one whose retail
    plan has no price for the line. This is a link on our side only: nothing
    changes on the line itself.

    `name`, `forcePrivateCli` and `defaultState` change the line as its
    portal page does.

    `number` makes another of your numbers the line's number. We move it onto
    the line and send its calls there, and it becomes the line's
    `defaultCallerId`. A line's caller ID is always the number on the line,
    so `defaultCallerId` cannot be sent: it is a 422. The number must be one
    of your active numbers, not on another residential line, and not a 13 or
    1300 number. A spare number with no emergency address takes the address
    of the line's current number. The number the line had leaves the line in
    the same change. It goes back to your spare numbers, routed to
    Disconnected. It is still yours and still billed, with its emergency
    address. Release it when you no longer need it.

    `safetyReason: true` changes the line's number for a safety reason:
    domestic or family violence, or life-threatening or unwelcome
    communications. No charge is raised for the change, and you must not
    charge your end user for it. With `number`, that number takes over now.
    Without it, we order a new one of the same type and area, at the same
    emergency address, and it takes over once it is allocated. A 13, 1300 or
    1800 is replaced by a geographic number in the area of its emergency
    address. So is a geographic number when we have no other in its own area.
    When we have none ready, we get one, at no charge. If we can't, the order
    fails, the line keeps its number and our team is asked to find one. The
    number the line had is released once the new one takes over: its billing
    stops, and it is held for 12 months. This cannot be undone. The answer's `safetyNumberChange`
    says how far it has got, and names the order to read when there is one. A
    line with no number is a 422, and so is one with a new number already on
    order this way.

    `recordingEnabled` orders or cancels call recording on the line, as on a
    trunk: the same monthly charge and the same acknowledgement.

    A line we have cancelled reads as `cancelled`, and this answers 422.

    A request that sends none of these is a 422. When one part is refused,
    nothing changes.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateResidentialLineBody): `plan` is required unless the request sends another of
            these fields.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateResidentialLineResponse200
     """


    return sync_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,
    body: UpdateResidentialLineBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateResidentialLineResponse200]:
    """ Change a Residential Line

     >**Required Scope(s):** voice:update

    Moves an active line to the other plan, from today. The old plan is
    billed up to today: when this month was already charged, your next
    invoice credits its unused days. The new plan is charged pro rata for the
    rest of the month. The answer's `planChange` gives each charge and credit,
    as `GET /residential-lines/{username}/plan-change-preview` gives them
    before you send it. A line that is not active is a 422. So is a change
    onto the plan it is already on.

    It also sets your own `externalRef` and `metadata` on the line, with or
    without a plan. A reference another of your trunks or lines holds is a
    422.

    `endUser` gives the line to one of your end users, by its number, as
    Assign End User on the portal's line page does. The line then shows in
    that end user's portal, and its calls go on their bills. `null` takes the
    line back, so it is your own again. Leave `endUser` out to keep it as it
    is. An unknown or archived end user is a 422, and so is one whose retail
    plan has no price for the line. This is a link on our side only: nothing
    changes on the line itself.

    `name`, `forcePrivateCli` and `defaultState` change the line as its
    portal page does.

    `number` makes another of your numbers the line's number. We move it onto
    the line and send its calls there, and it becomes the line's
    `defaultCallerId`. A line's caller ID is always the number on the line,
    so `defaultCallerId` cannot be sent: it is a 422. The number must be one
    of your active numbers, not on another residential line, and not a 13 or
    1300 number. A spare number with no emergency address takes the address
    of the line's current number. The number the line had leaves the line in
    the same change. It goes back to your spare numbers, routed to
    Disconnected. It is still yours and still billed, with its emergency
    address. Release it when you no longer need it.

    `safetyReason: true` changes the line's number for a safety reason:
    domestic or family violence, or life-threatening or unwelcome
    communications. No charge is raised for the change, and you must not
    charge your end user for it. With `number`, that number takes over now.
    Without it, we order a new one of the same type and area, at the same
    emergency address, and it takes over once it is allocated. A 13, 1300 or
    1800 is replaced by a geographic number in the area of its emergency
    address. So is a geographic number when we have no other in its own area.
    When we have none ready, we get one, at no charge. If we can't, the order
    fails, the line keeps its number and our team is asked to find one. The
    number the line had is released once the new one takes over: its billing
    stops, and it is held for 12 months. This cannot be undone. The answer's `safetyNumberChange`
    says how far it has got, and names the order to read when there is one. A
    line with no number is a 422, and so is one with a new number already on
    order this way.

    `recordingEnabled` orders or cancels call recording on the line, as on a
    trunk: the same monthly charge and the same acknowledgement.

    A line we have cancelled reads as `cancelled`, and this answers 422.

    A request that sends none of these is a 422. When one part is refused,
    nothing changes.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateResidentialLineBody): `plan` is required unless the request sends another of
            these fields.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateResidentialLineResponse200]
     """


    kwargs = _get_kwargs(
        username=username,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,
    body: UpdateResidentialLineBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateResidentialLineResponse200 | None:
    """ Change a Residential Line

     >**Required Scope(s):** voice:update

    Moves an active line to the other plan, from today. The old plan is
    billed up to today: when this month was already charged, your next
    invoice credits its unused days. The new plan is charged pro rata for the
    rest of the month. The answer's `planChange` gives each charge and credit,
    as `GET /residential-lines/{username}/plan-change-preview` gives them
    before you send it. A line that is not active is a 422. So is a change
    onto the plan it is already on.

    It also sets your own `externalRef` and `metadata` on the line, with or
    without a plan. A reference another of your trunks or lines holds is a
    422.

    `endUser` gives the line to one of your end users, by its number, as
    Assign End User on the portal's line page does. The line then shows in
    that end user's portal, and its calls go on their bills. `null` takes the
    line back, so it is your own again. Leave `endUser` out to keep it as it
    is. An unknown or archived end user is a 422, and so is one whose retail
    plan has no price for the line. This is a link on our side only: nothing
    changes on the line itself.

    `name`, `forcePrivateCli` and `defaultState` change the line as its
    portal page does.

    `number` makes another of your numbers the line's number. We move it onto
    the line and send its calls there, and it becomes the line's
    `defaultCallerId`. A line's caller ID is always the number on the line,
    so `defaultCallerId` cannot be sent: it is a 422. The number must be one
    of your active numbers, not on another residential line, and not a 13 or
    1300 number. A spare number with no emergency address takes the address
    of the line's current number. The number the line had leaves the line in
    the same change. It goes back to your spare numbers, routed to
    Disconnected. It is still yours and still billed, with its emergency
    address. Release it when you no longer need it.

    `safetyReason: true` changes the line's number for a safety reason:
    domestic or family violence, or life-threatening or unwelcome
    communications. No charge is raised for the change, and you must not
    charge your end user for it. With `number`, that number takes over now.
    Without it, we order a new one of the same type and area, at the same
    emergency address, and it takes over once it is allocated. A 13, 1300 or
    1800 is replaced by a geographic number in the area of its emergency
    address. So is a geographic number when we have no other in its own area.
    When we have none ready, we get one, at no charge. If we can't, the order
    fails, the line keeps its number and our team is asked to find one. The
    number the line had is released once the new one takes over: its billing
    stops, and it is held for 12 months. This cannot be undone. The answer's `safetyNumberChange`
    says how far it has got, and names the order to read when there is one. A
    line with no number is a 422, and so is one with a new number already on
    order this way.

    `recordingEnabled` orders or cancels call recording on the line, as on a
    trunk: the same monthly charge and the same acknowledgement.

    A line we have cancelled reads as `cancelled`, and this answers 422.

    A request that sends none of these is a 422. When one part is refused,
    nothing changes.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateResidentialLineBody): `plan` is required unless the request sends another of
            these fields.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateResidentialLineResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
