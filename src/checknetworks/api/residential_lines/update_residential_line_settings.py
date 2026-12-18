from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.update_residential_line_settings_body import UpdateResidentialLineSettingsBody
from ...models.update_residential_line_settings_response_200 import UpdateResidentialLineSettingsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    username: str,
    *,
    body: UpdateResidentialLineSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/residential-lines/{username}/settings".format(username=quote(str(username), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UpdateResidentialLineSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateResidentialLineSettingsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UpdateResidentialLineSettingsResponse200]:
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
    body: UpdateResidentialLineSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateResidentialLineSettingsResponse200]:
    """ Update a Residential Line's Call Settings

     >**Required Scope(s):** voice:update

    Changes any of the line's call settings. A setting you leave out keeps its
    value. Turning forwarding on needs a `destination` of 6 to 15 digits.
    So does turning on `forwardBusy`, `forwardNoAnswer` or
    `forwardUnreachable`, which forward a call the line can't take instead
    of sending it to voicemail. `blockedCallers` replaces the line's list.
    The change reaches the line within a minute. The portal and the end
    user's star codes see the same settings.

    `callingPermissions` is the line's call barring. Send it to replace the
    line's list, with any class, as on a trunk. Leave it out to keep the
    barring as it is.

    The line's calling limits are set here too, as on a trunk:
    `maxInternational`, `allowedCountries` and `dailySpendCapExGst`. Send
    `maxInternational` in the same request that adds `International`. A
    request with only these and `callingPermissions` changes nothing else.

    Everything is checked before anything is saved, so a `422` changes
    nothing.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateResidentialLineSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateResidentialLineSettingsResponse200]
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
    body: UpdateResidentialLineSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateResidentialLineSettingsResponse200 | None:
    """ Update a Residential Line's Call Settings

     >**Required Scope(s):** voice:update

    Changes any of the line's call settings. A setting you leave out keeps its
    value. Turning forwarding on needs a `destination` of 6 to 15 digits.
    So does turning on `forwardBusy`, `forwardNoAnswer` or
    `forwardUnreachable`, which forward a call the line can't take instead
    of sending it to voicemail. `blockedCallers` replaces the line's list.
    The change reaches the line within a minute. The portal and the end
    user's star codes see the same settings.

    `callingPermissions` is the line's call barring. Send it to replace the
    line's list, with any class, as on a trunk. Leave it out to keep the
    barring as it is.

    The line's calling limits are set here too, as on a trunk:
    `maxInternational`, `allowedCountries` and `dailySpendCapExGst`. Send
    `maxInternational` in the same request that adds `International`. A
    request with only these and `callingPermissions` changes nothing else.

    Everything is checked before anything is saved, so a `422` changes
    nothing.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateResidentialLineSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateResidentialLineSettingsResponse200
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
    body: UpdateResidentialLineSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | UpdateResidentialLineSettingsResponse200]:
    """ Update a Residential Line's Call Settings

     >**Required Scope(s):** voice:update

    Changes any of the line's call settings. A setting you leave out keeps its
    value. Turning forwarding on needs a `destination` of 6 to 15 digits.
    So does turning on `forwardBusy`, `forwardNoAnswer` or
    `forwardUnreachable`, which forward a call the line can't take instead
    of sending it to voicemail. `blockedCallers` replaces the line's list.
    The change reaches the line within a minute. The portal and the end
    user's star codes see the same settings.

    `callingPermissions` is the line's call barring. Send it to replace the
    line's list, with any class, as on a trunk. Leave it out to keep the
    barring as it is.

    The line's calling limits are set here too, as on a trunk:
    `maxInternational`, `allowedCountries` and `dailySpendCapExGst`. Send
    `maxInternational` in the same request that adds `International`. A
    request with only these and `callingPermissions` changes nothing else.

    Everything is checked before anything is saved, so a `422` changes
    nothing.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateResidentialLineSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UpdateResidentialLineSettingsResponse200]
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
    body: UpdateResidentialLineSettingsBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | UpdateResidentialLineSettingsResponse200 | None:
    """ Update a Residential Line's Call Settings

     >**Required Scope(s):** voice:update

    Changes any of the line's call settings. A setting you leave out keeps its
    value. Turning forwarding on needs a `destination` of 6 to 15 digits.
    So does turning on `forwardBusy`, `forwardNoAnswer` or
    `forwardUnreachable`, which forward a call the line can't take instead
    of sending it to voicemail. `blockedCallers` replaces the line's list.
    The change reaches the line within a minute. The portal and the end
    user's star codes see the same settings.

    `callingPermissions` is the line's call barring. Send it to replace the
    line's list, with any class, as on a trunk. Leave it out to keep the
    barring as it is.

    The line's calling limits are set here too, as on a trunk:
    `maxInternational`, `allowedCountries` and `dailySpendCapExGst`. Send
    `maxInternational` in the same request that adds `International`. A
    request with only these and `callingPermissions` changes nothing else.

    Everything is checked before anything is saved, so a `422` changes
    nothing.

    Args:
        username (str):
        idempotency_key (str | Unset):
        body (UpdateResidentialLineSettingsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UpdateResidentialLineSettingsResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
