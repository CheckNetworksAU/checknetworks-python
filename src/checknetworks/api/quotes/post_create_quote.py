from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_create_quote_body import PostCreateQuoteBody
from ...models.post_create_quote_response_201 import PostCreateQuoteResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostCreateQuoteBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/quotes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostCreateQuoteResponse201 | None:
    if response.status_code == 201:
        response_201 = PostCreateQuoteResponse201.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostCreateQuoteResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostCreateQuoteBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostCreateQuoteResponse201]:
    """ Create an Enterprise Ethernet (EE) Fibre Build Contribution (FBC) Quote

     A successful request answers "Acknowledged". Repeat the request for a location with an in-date
    quote, or one the carrier is still working, and you get that quote back. We do not ask the carrier
    again.
    The carrier works the quote over hours or days. We send the `quote.completed`,
    `quote.actionRequired` or `quote.closed` webhook when the quote is priced, held waiting on you
    ("Action Required"), or ends unpriced. We also email your users who have EE quote updates on. Read
    the quote any time with `GET /nbn/quotes/{quoteId}`.

    To try this call without reaching the carrier, use the
    [sandbox](https://api.checknetworks.tools/docs/start/sandbox/) with one of your account's [test
    addresses](https://api.checknetworks.tools/docs/start/sandbox/#addresses).

    The 400 response can carry these nbn error codes:
    |Type|Code|Message|
    |---|---|---|
    |ValidationException|001000|The following mandatory field is not provided: %fieldName%|
    |ValidationException|001003|Incorrect enumeration of %enumeration% provided for field %fieldName%|
    |ValidationException|001012|The value for %fieldName% : %fieldValue% is in an invalid format|
    |ValidationException|001015|The value of %fieldName% %value% is invalid|
    |InvalidAddressException|005036|The requested location is currently not serviceable|
    |InvalidAddressException|012000|The NBN Location ID provided in the request : %NBN Location ID% does
    not result in a valid NBN Location Address match|

    Args:
        idempotency_key (str | Unset):
        body (PostCreateQuoteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostCreateQuoteResponse201]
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
    body: PostCreateQuoteBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostCreateQuoteResponse201 | None:
    """ Create an Enterprise Ethernet (EE) Fibre Build Contribution (FBC) Quote

     A successful request answers "Acknowledged". Repeat the request for a location with an in-date
    quote, or one the carrier is still working, and you get that quote back. We do not ask the carrier
    again.
    The carrier works the quote over hours or days. We send the `quote.completed`,
    `quote.actionRequired` or `quote.closed` webhook when the quote is priced, held waiting on you
    ("Action Required"), or ends unpriced. We also email your users who have EE quote updates on. Read
    the quote any time with `GET /nbn/quotes/{quoteId}`.

    To try this call without reaching the carrier, use the
    [sandbox](https://api.checknetworks.tools/docs/start/sandbox/) with one of your account's [test
    addresses](https://api.checknetworks.tools/docs/start/sandbox/#addresses).

    The 400 response can carry these nbn error codes:
    |Type|Code|Message|
    |---|---|---|
    |ValidationException|001000|The following mandatory field is not provided: %fieldName%|
    |ValidationException|001003|Incorrect enumeration of %enumeration% provided for field %fieldName%|
    |ValidationException|001012|The value for %fieldName% : %fieldValue% is in an invalid format|
    |ValidationException|001015|The value of %fieldName% %value% is invalid|
    |InvalidAddressException|005036|The requested location is currently not serviceable|
    |InvalidAddressException|012000|The NBN Location ID provided in the request : %NBN Location ID% does
    not result in a valid NBN Location Address match|

    Args:
        idempotency_key (str | Unset):
        body (PostCreateQuoteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostCreateQuoteResponse201
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostCreateQuoteBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostCreateQuoteResponse201]:
    """ Create an Enterprise Ethernet (EE) Fibre Build Contribution (FBC) Quote

     A successful request answers "Acknowledged". Repeat the request for a location with an in-date
    quote, or one the carrier is still working, and you get that quote back. We do not ask the carrier
    again.
    The carrier works the quote over hours or days. We send the `quote.completed`,
    `quote.actionRequired` or `quote.closed` webhook when the quote is priced, held waiting on you
    ("Action Required"), or ends unpriced. We also email your users who have EE quote updates on. Read
    the quote any time with `GET /nbn/quotes/{quoteId}`.

    To try this call without reaching the carrier, use the
    [sandbox](https://api.checknetworks.tools/docs/start/sandbox/) with one of your account's [test
    addresses](https://api.checknetworks.tools/docs/start/sandbox/#addresses).

    The 400 response can carry these nbn error codes:
    |Type|Code|Message|
    |---|---|---|
    |ValidationException|001000|The following mandatory field is not provided: %fieldName%|
    |ValidationException|001003|Incorrect enumeration of %enumeration% provided for field %fieldName%|
    |ValidationException|001012|The value for %fieldName% : %fieldValue% is in an invalid format|
    |ValidationException|001015|The value of %fieldName% %value% is invalid|
    |InvalidAddressException|005036|The requested location is currently not serviceable|
    |InvalidAddressException|012000|The NBN Location ID provided in the request : %NBN Location ID% does
    not result in a valid NBN Location Address match|

    Args:
        idempotency_key (str | Unset):
        body (PostCreateQuoteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostCreateQuoteResponse201]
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
    body: PostCreateQuoteBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostCreateQuoteResponse201 | None:
    """ Create an Enterprise Ethernet (EE) Fibre Build Contribution (FBC) Quote

     A successful request answers "Acknowledged". Repeat the request for a location with an in-date
    quote, or one the carrier is still working, and you get that quote back. We do not ask the carrier
    again.
    The carrier works the quote over hours or days. We send the `quote.completed`,
    `quote.actionRequired` or `quote.closed` webhook when the quote is priced, held waiting on you
    ("Action Required"), or ends unpriced. We also email your users who have EE quote updates on. Read
    the quote any time with `GET /nbn/quotes/{quoteId}`.

    To try this call without reaching the carrier, use the
    [sandbox](https://api.checknetworks.tools/docs/start/sandbox/) with one of your account's [test
    addresses](https://api.checknetworks.tools/docs/start/sandbox/#addresses).

    The 400 response can carry these nbn error codes:
    |Type|Code|Message|
    |---|---|---|
    |ValidationException|001000|The following mandatory field is not provided: %fieldName%|
    |ValidationException|001003|Incorrect enumeration of %enumeration% provided for field %fieldName%|
    |ValidationException|001012|The value for %fieldName% : %fieldValue% is in an invalid format|
    |ValidationException|001015|The value of %fieldName% %value% is invalid|
    |InvalidAddressException|005036|The requested location is currently not serviceable|
    |InvalidAddressException|012000|The NBN Location ID provided in the request : %NBN Location ID% does
    not result in a valid NBN Location Address match|

    Args:
        idempotency_key (str | Unset):
        body (PostCreateQuoteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostCreateQuoteResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
