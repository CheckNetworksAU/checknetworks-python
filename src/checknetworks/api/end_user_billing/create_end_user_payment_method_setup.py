from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_end_user_payment_method_setup_body import CreateEndUserPaymentMethodSetupBody
from ...models.create_end_user_payment_method_setup_response_201 import CreateEndUserPaymentMethodSetupResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    end_user: str,
    *,
    body: CreateEndUserPaymentMethodSetupBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/end-users/{end_user}/payment-method-setups".format(end_user=quote(str(end_user), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateEndUserPaymentMethodSetupResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateEndUserPaymentMethodSetupResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateEndUserPaymentMethodSetupResponse201 | Error]:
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
    body: CreateEndUserPaymentMethodSetupBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserPaymentMethodSetupResponse201 | Error]:
    """ Start an End User's Card or Direct Debit Setup

     >**Required Scope(s):** retail:update

    Returns the page where an end user stores a card or sets up direct
    debit with your own payment gateway. Send them to `url` from your own
    app. They need no login to your end-user portal.

    The page is Stripe's for a `card` and GoCardless's for `direct_debit`.
    The gateway must be connected and working, see `GET
    /retail/payment-gateways`. When the end user finishes, we check the card
    or mandate with the gateway and store it, as the portal does. It is their
    default when they have no other. We then send them to `returnUrl` with
    `paymentMethodSetup` added to its query:

    | `paymentMethodSetup` | Means |
    |---|---|
    | `succeeded` | The card or direct debit is stored and active. |
    | `cancelled` | The end user went back from Stripe's page. Nothing was stored. |
    | `failed` | The gateway didn't confirm it. Nothing can be charged. Start again. |

    An end user who leaves GoCardless's page isn't sent back, as GoCardless
    has no way to cancel. Anyone can type `paymentMethodSetup` into an
    address, so use it to choose what you show, not as proof.

    `returnUrl` must be an `https` address on your own website's host or your
    end-user portal's domain. Each setup finishes once. Starting another of
    the same method for the end user replaces the one before.

    Storing a card or direct debit doesn't turn automatic payments on.

    `card` answers `422` when your card gateway is Square, which has no page
    of its own. Use a sign-in link that lands on `payment-methods` instead,
    see `POST /end-users/{endUser}/portal-sessions`. The call also answers
    `422` when your PSA bills the end user or they are archived, `409` when
    they already have a direct debit, and `404` when your account does not
    bill its end users.

    We record the setup, and the card or direct debit it stores, in the audit
    log, naming the API key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPaymentMethodSetupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserPaymentMethodSetupResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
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
    body: CreateEndUserPaymentMethodSetupBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserPaymentMethodSetupResponse201 | Error | None:
    """ Start an End User's Card or Direct Debit Setup

     >**Required Scope(s):** retail:update

    Returns the page where an end user stores a card or sets up direct
    debit with your own payment gateway. Send them to `url` from your own
    app. They need no login to your end-user portal.

    The page is Stripe's for a `card` and GoCardless's for `direct_debit`.
    The gateway must be connected and working, see `GET
    /retail/payment-gateways`. When the end user finishes, we check the card
    or mandate with the gateway and store it, as the portal does. It is their
    default when they have no other. We then send them to `returnUrl` with
    `paymentMethodSetup` added to its query:

    | `paymentMethodSetup` | Means |
    |---|---|
    | `succeeded` | The card or direct debit is stored and active. |
    | `cancelled` | The end user went back from Stripe's page. Nothing was stored. |
    | `failed` | The gateway didn't confirm it. Nothing can be charged. Start again. |

    An end user who leaves GoCardless's page isn't sent back, as GoCardless
    has no way to cancel. Anyone can type `paymentMethodSetup` into an
    address, so use it to choose what you show, not as proof.

    `returnUrl` must be an `https` address on your own website's host or your
    end-user portal's domain. Each setup finishes once. Starting another of
    the same method for the end user replaces the one before.

    Storing a card or direct debit doesn't turn automatic payments on.

    `card` answers `422` when your card gateway is Square, which has no page
    of its own. Use a sign-in link that lands on `payment-methods` instead,
    see `POST /end-users/{endUser}/portal-sessions`. The call also answers
    `422` when your PSA bills the end user or they are archived, `409` when
    they already have a direct debit, and `404` when your account does not
    bill its end users.

    We record the setup, and the card or direct debit it stores, in the audit
    log, naming the API key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPaymentMethodSetupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserPaymentMethodSetupResponse201 | Error
     """


    return sync_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    end_user: str,
    *,
    client: AuthenticatedClient,
    body: CreateEndUserPaymentMethodSetupBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateEndUserPaymentMethodSetupResponse201 | Error]:
    """ Start an End User's Card or Direct Debit Setup

     >**Required Scope(s):** retail:update

    Returns the page where an end user stores a card or sets up direct
    debit with your own payment gateway. Send them to `url` from your own
    app. They need no login to your end-user portal.

    The page is Stripe's for a `card` and GoCardless's for `direct_debit`.
    The gateway must be connected and working, see `GET
    /retail/payment-gateways`. When the end user finishes, we check the card
    or mandate with the gateway and store it, as the portal does. It is their
    default when they have no other. We then send them to `returnUrl` with
    `paymentMethodSetup` added to its query:

    | `paymentMethodSetup` | Means |
    |---|---|
    | `succeeded` | The card or direct debit is stored and active. |
    | `cancelled` | The end user went back from Stripe's page. Nothing was stored. |
    | `failed` | The gateway didn't confirm it. Nothing can be charged. Start again. |

    An end user who leaves GoCardless's page isn't sent back, as GoCardless
    has no way to cancel. Anyone can type `paymentMethodSetup` into an
    address, so use it to choose what you show, not as proof.

    `returnUrl` must be an `https` address on your own website's host or your
    end-user portal's domain. Each setup finishes once. Starting another of
    the same method for the end user replaces the one before.

    Storing a card or direct debit doesn't turn automatic payments on.

    `card` answers `422` when your card gateway is Square, which has no page
    of its own. Use a sign-in link that lands on `payment-methods` instead,
    see `POST /end-users/{endUser}/portal-sessions`. The call also answers
    `422` when your PSA bills the end user or they are archived, `409` when
    they already have a direct debit, and `404` when your account does not
    bill its end users.

    We record the setup, and the card or direct debit it stores, in the audit
    log, naming the API key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPaymentMethodSetupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateEndUserPaymentMethodSetupResponse201 | Error]
     """


    kwargs = _get_kwargs(
        end_user=end_user,
body=body,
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
    body: CreateEndUserPaymentMethodSetupBody,
    idempotency_key: str | Unset = UNSET,

) -> CreateEndUserPaymentMethodSetupResponse201 | Error | None:
    """ Start an End User's Card or Direct Debit Setup

     >**Required Scope(s):** retail:update

    Returns the page where an end user stores a card or sets up direct
    debit with your own payment gateway. Send them to `url` from your own
    app. They need no login to your end-user portal.

    The page is Stripe's for a `card` and GoCardless's for `direct_debit`.
    The gateway must be connected and working, see `GET
    /retail/payment-gateways`. When the end user finishes, we check the card
    or mandate with the gateway and store it, as the portal does. It is their
    default when they have no other. We then send them to `returnUrl` with
    `paymentMethodSetup` added to its query:

    | `paymentMethodSetup` | Means |
    |---|---|
    | `succeeded` | The card or direct debit is stored and active. |
    | `cancelled` | The end user went back from Stripe's page. Nothing was stored. |
    | `failed` | The gateway didn't confirm it. Nothing can be charged. Start again. |

    An end user who leaves GoCardless's page isn't sent back, as GoCardless
    has no way to cancel. Anyone can type `paymentMethodSetup` into an
    address, so use it to choose what you show, not as proof.

    `returnUrl` must be an `https` address on your own website's host or your
    end-user portal's domain. Each setup finishes once. Starting another of
    the same method for the end user replaces the one before.

    Storing a card or direct debit doesn't turn automatic payments on.

    `card` answers `422` when your card gateway is Square, which has no page
    of its own. Use a sign-in link that lands on `payment-methods` instead,
    see `POST /end-users/{endUser}/portal-sessions`. The call also answers
    `422` when your PSA bills the end user or they are archived, `409` when
    they already have a direct debit, and `404` when your account does not
    bill its end users.

    We record the setup, and the card or direct debit it stores, in the audit
    log, naming the API key.

    Args:
        end_user (str):
        idempotency_key (str | Unset):
        body (CreateEndUserPaymentMethodSetupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateEndUserPaymentMethodSetupResponse201 | Error
     """


    return (await asyncio_detailed(
        end_user=end_user,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
