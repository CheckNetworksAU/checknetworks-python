from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_recording_delivery_body import SetRecordingDeliveryBody
from ...models.set_recording_delivery_response_200 import SetRecordingDeliveryResponse200
from ...models.set_recording_delivery_response_201 import SetRecordingDeliveryResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: SetRecordingDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/voice/recording-delivery",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetRecordingDeliveryResponse200 | SetRecordingDeliveryResponse201 | None:
    if response.status_code == 200:
        response_200 = SetRecordingDeliveryResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 201:
        response_201 = SetRecordingDeliveryResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetRecordingDeliveryResponse200 | SetRecordingDeliveryResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SetRecordingDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetRecordingDeliveryResponse200 | SetRecordingDeliveryResponse201]:
    """ Set Recording Delivery

     >**Required Scope(s):** voice:update, recordings:read

    Copies each new call recording to your own storage, as the Recording
    Delivery page of the portal does. The target receives every recording on
    your account, so the key needs `recordings:read` as well as
    `voice:update`.

    We write a small test file (`.checknetworks-connection-test`) before
    saving and try to remove it; if it does not land, nothing is saved and
    the call answers `422` with the reason under `connection`.

    Recordings made from the first save, or from setting `active` back to
    `true`, are copied; none from before. Each lands as
    `YYYY/MM/DD/<recording id>.wav` under the folder you give, dated in UTC;
    the recording id is the `id` of `GET /voice/recordings`. A copy that
    fails is tried again for about a day, and the technical contact is
    emailed when copies start failing. Once the target is fixed, `POST
    /voice/recording-delivery/resend-failed` sends the copies that failed
    for good again.

    Secrets are write-only. On a change of the same kind, leave them out to
    keep the ones we hold.

    - `s3`: `bucket`, `accessKeyId` and `secretAccessKey`; `endpoint` (an
      https URL, blank for Amazon S3), `region`, `prefix` and `pathStyle`
      as your provider needs. The key needs only to write objects.
    - `sftp`: `host`, `username` and `privateKey` (OpenSSH or PEM, with no
      passphrase, whose public half is in the user's `authorized_keys`);
      `port` (22) and `path`. We pin the server's host key when you set it,
      and a changed key fails until you set it again, which trusts the new
      key.

    Hosts and endpoints must resolve to public addresses.

    Args:
        idempotency_key (str | Unset):
        body (SetRecordingDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetRecordingDeliveryResponse200 | SetRecordingDeliveryResponse201]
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
    body: SetRecordingDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetRecordingDeliveryResponse200 | SetRecordingDeliveryResponse201 | None:
    """ Set Recording Delivery

     >**Required Scope(s):** voice:update, recordings:read

    Copies each new call recording to your own storage, as the Recording
    Delivery page of the portal does. The target receives every recording on
    your account, so the key needs `recordings:read` as well as
    `voice:update`.

    We write a small test file (`.checknetworks-connection-test`) before
    saving and try to remove it; if it does not land, nothing is saved and
    the call answers `422` with the reason under `connection`.

    Recordings made from the first save, or from setting `active` back to
    `true`, are copied; none from before. Each lands as
    `YYYY/MM/DD/<recording id>.wav` under the folder you give, dated in UTC;
    the recording id is the `id` of `GET /voice/recordings`. A copy that
    fails is tried again for about a day, and the technical contact is
    emailed when copies start failing. Once the target is fixed, `POST
    /voice/recording-delivery/resend-failed` sends the copies that failed
    for good again.

    Secrets are write-only. On a change of the same kind, leave them out to
    keep the ones we hold.

    - `s3`: `bucket`, `accessKeyId` and `secretAccessKey`; `endpoint` (an
      https URL, blank for Amazon S3), `region`, `prefix` and `pathStyle`
      as your provider needs. The key needs only to write objects.
    - `sftp`: `host`, `username` and `privateKey` (OpenSSH or PEM, with no
      passphrase, whose public half is in the user's `authorized_keys`);
      `port` (22) and `path`. We pin the server's host key when you set it,
      and a changed key fails until you set it again, which trusts the new
      key.

    Hosts and endpoints must resolve to public addresses.

    Args:
        idempotency_key (str | Unset):
        body (SetRecordingDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetRecordingDeliveryResponse200 | SetRecordingDeliveryResponse201
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SetRecordingDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetRecordingDeliveryResponse200 | SetRecordingDeliveryResponse201]:
    """ Set Recording Delivery

     >**Required Scope(s):** voice:update, recordings:read

    Copies each new call recording to your own storage, as the Recording
    Delivery page of the portal does. The target receives every recording on
    your account, so the key needs `recordings:read` as well as
    `voice:update`.

    We write a small test file (`.checknetworks-connection-test`) before
    saving and try to remove it; if it does not land, nothing is saved and
    the call answers `422` with the reason under `connection`.

    Recordings made from the first save, or from setting `active` back to
    `true`, are copied; none from before. Each lands as
    `YYYY/MM/DD/<recording id>.wav` under the folder you give, dated in UTC;
    the recording id is the `id` of `GET /voice/recordings`. A copy that
    fails is tried again for about a day, and the technical contact is
    emailed when copies start failing. Once the target is fixed, `POST
    /voice/recording-delivery/resend-failed` sends the copies that failed
    for good again.

    Secrets are write-only. On a change of the same kind, leave them out to
    keep the ones we hold.

    - `s3`: `bucket`, `accessKeyId` and `secretAccessKey`; `endpoint` (an
      https URL, blank for Amazon S3), `region`, `prefix` and `pathStyle`
      as your provider needs. The key needs only to write objects.
    - `sftp`: `host`, `username` and `privateKey` (OpenSSH or PEM, with no
      passphrase, whose public half is in the user's `authorized_keys`);
      `port` (22) and `path`. We pin the server's host key when you set it,
      and a changed key fails until you set it again, which trusts the new
      key.

    Hosts and endpoints must resolve to public addresses.

    Args:
        idempotency_key (str | Unset):
        body (SetRecordingDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetRecordingDeliveryResponse200 | SetRecordingDeliveryResponse201]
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
    body: SetRecordingDeliveryBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetRecordingDeliveryResponse200 | SetRecordingDeliveryResponse201 | None:
    """ Set Recording Delivery

     >**Required Scope(s):** voice:update, recordings:read

    Copies each new call recording to your own storage, as the Recording
    Delivery page of the portal does. The target receives every recording on
    your account, so the key needs `recordings:read` as well as
    `voice:update`.

    We write a small test file (`.checknetworks-connection-test`) before
    saving and try to remove it; if it does not land, nothing is saved and
    the call answers `422` with the reason under `connection`.

    Recordings made from the first save, or from setting `active` back to
    `true`, are copied; none from before. Each lands as
    `YYYY/MM/DD/<recording id>.wav` under the folder you give, dated in UTC;
    the recording id is the `id` of `GET /voice/recordings`. A copy that
    fails is tried again for about a day, and the technical contact is
    emailed when copies start failing. Once the target is fixed, `POST
    /voice/recording-delivery/resend-failed` sends the copies that failed
    for good again.

    Secrets are write-only. On a change of the same kind, leave them out to
    keep the ones we hold.

    - `s3`: `bucket`, `accessKeyId` and `secretAccessKey`; `endpoint` (an
      https URL, blank for Amazon S3), `region`, `prefix` and `pathStyle`
      as your provider needs. The key needs only to write objects.
    - `sftp`: `host`, `username` and `privateKey` (OpenSSH or PEM, with no
      passphrase, whose public half is in the user's `authorized_keys`);
      `port` (22) and `path`. We pin the server's host key when you set it,
      and a changed key fails until you set it again, which trusts the new
      key.

    Hosts and endpoints must resolve to public addresses.

    Args:
        idempotency_key (str | Unset):
        body (SetRecordingDeliveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetRecordingDeliveryResponse200 | SetRecordingDeliveryResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
