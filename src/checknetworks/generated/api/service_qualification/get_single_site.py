from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_single_site_site_restriction import check_get_single_site_site_restriction
from ...models.get_single_site_site_restriction import GetSingleSiteSiteRestriction
from ...models.service_qualification import ServiceQualification
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,
    potsInterconnect: str | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    serviceRef: str | Unset = UNSET,
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET,
    customerAuthorityDate: datetime.date | datetime.datetime | Unset = UNSET,
    site_restriction: GetSingleSiteSiteRestriction | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["loc_id"] = loc_id

    params["locId"] = locId

    params["pots_interconnect"] = pots_interconnect

    params["potsInterconnect"] = potsInterconnect

    params["service_ref"] = service_ref

    params["serviceRef"] = serviceRef

    json_customer_authority_date: str | Unset
    if isinstance(customer_authority_date, Unset):
        json_customer_authority_date = UNSET
    elif isinstance(customer_authority_date, datetime.date):
        json_customer_authority_date = customer_authority_date.isoformat()
    else:
        json_customer_authority_date = customer_authority_date.isoformat()

    params["customer_authority_date"] = json_customer_authority_date

    json_customerAuthorityDate: str | Unset
    if isinstance(customerAuthorityDate, Unset):
        json_customerAuthorityDate = UNSET
    elif isinstance(customerAuthorityDate, datetime.date):
        json_customerAuthorityDate = customerAuthorityDate.isoformat()
    else:
        json_customerAuthorityDate = customerAuthorityDate.isoformat()

    params["customerAuthorityDate"] = json_customerAuthorityDate

    json_site_restriction: str | Unset = UNSET
    if not isinstance(site_restriction, Unset):
        json_site_restriction = site_restriction

    params["site_restriction"] = json_site_restriction


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/service_qualification/single_site",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ServiceQualification | None:
    if response.status_code == 200:
        response_200 = ServiceQualification.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ServiceQualification]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,
    potsInterconnect: str | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    serviceRef: str | Unset = UNSET,
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET,
    customerAuthorityDate: datetime.date | datetime.datetime | Unset = UNSET,
    site_restriction: GetSingleSiteSiteRestriction | Unset = UNSET,

) -> Response[Error | ServiceQualification]:
    """ Site Qualification query for a single NBN Location ID

     nbn's own single-site qualification, as Kinetix returns it and without a `result` wrapper. Response
    can include serviceability status, service class, primary access technology, bandwidth rates, new
    development charges and more.

    NBN error codes surfaced via the 400 response include:
    |Type|Code|Message|
    |---|---|---|
    |TechnicalException|000000|A technical error has occurred during the processing of the request.|
    |ValidationException|001000|The following mandatory field or fields are not provided - %field1%,
    %field2%, ....|
    |ValidationException|001001|Field length of %fieldName% is invalid, the length provided is
    %providedLengthOfField% but it should be %acceptedLengthOfField%|
    |ValidationException|001002|Invalid parameter combination- %parameter1% cannot be provided with
    %parameter2%, ...|
    |ValidationException|001004|Invalid parameter combination: %parameter1% cannot be provided with
    %parameter2% ...|
    |ValidationException|001005|The following field or fields should not be provided for this operation-
    %field1%, %field2%, ....|
    |ValidationException|001011|At least one of the following fields must be provided: %field1%,
    %field2% ....|
    |ValidationException|001012|The value for %field name% = %field value% is in an invalid format.|
    |ValidationException|001013|The value for %fieldname% is outside of the allowable range : %Date
    Range%|
    |ValidationException|001015|The value of %fieldname% %fieldvalue% is invalid.|
    |ValidationException|001207|Rejected - Invalid request. [%fieldname%]: [%field value%] is invalid.|
    |NotAllowedException|008000|The operation cannot be performed with the specified parameters:
    %parameter1%, %parameter2%, ....|
    |RecordNotFoundException|011000|No records were found to match the %fieldName% %fieldValue%
    specified in the request.|
    |InvalidAddressException|012000|There are no matches for the address details provided in the
    request.|

    Args:
        loc_id (str | Unset):
        locId (str | Unset):
        pots_interconnect (str | Unset):
        potsInterconnect (str | Unset):
        service_ref (str | Unset):
        serviceRef (str | Unset):
        customer_authority_date (datetime.date | datetime.datetime | Unset):
        customerAuthorityDate (datetime.date | datetime.datetime | Unset):
        site_restriction (GetSingleSiteSiteRestriction | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ServiceQualification]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
locId=locId,
pots_interconnect=pots_interconnect,
potsInterconnect=potsInterconnect,
service_ref=service_ref,
serviceRef=serviceRef,
customer_authority_date=customer_authority_date,
customerAuthorityDate=customerAuthorityDate,
site_restriction=site_restriction,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,
    potsInterconnect: str | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    serviceRef: str | Unset = UNSET,
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET,
    customerAuthorityDate: datetime.date | datetime.datetime | Unset = UNSET,
    site_restriction: GetSingleSiteSiteRestriction | Unset = UNSET,

) -> Error | ServiceQualification | None:
    """ Site Qualification query for a single NBN Location ID

     nbn's own single-site qualification, as Kinetix returns it and without a `result` wrapper. Response
    can include serviceability status, service class, primary access technology, bandwidth rates, new
    development charges and more.

    NBN error codes surfaced via the 400 response include:
    |Type|Code|Message|
    |---|---|---|
    |TechnicalException|000000|A technical error has occurred during the processing of the request.|
    |ValidationException|001000|The following mandatory field or fields are not provided - %field1%,
    %field2%, ....|
    |ValidationException|001001|Field length of %fieldName% is invalid, the length provided is
    %providedLengthOfField% but it should be %acceptedLengthOfField%|
    |ValidationException|001002|Invalid parameter combination- %parameter1% cannot be provided with
    %parameter2%, ...|
    |ValidationException|001004|Invalid parameter combination: %parameter1% cannot be provided with
    %parameter2% ...|
    |ValidationException|001005|The following field or fields should not be provided for this operation-
    %field1%, %field2%, ....|
    |ValidationException|001011|At least one of the following fields must be provided: %field1%,
    %field2% ....|
    |ValidationException|001012|The value for %field name% = %field value% is in an invalid format.|
    |ValidationException|001013|The value for %fieldname% is outside of the allowable range : %Date
    Range%|
    |ValidationException|001015|The value of %fieldname% %fieldvalue% is invalid.|
    |ValidationException|001207|Rejected - Invalid request. [%fieldname%]: [%field value%] is invalid.|
    |NotAllowedException|008000|The operation cannot be performed with the specified parameters:
    %parameter1%, %parameter2%, ....|
    |RecordNotFoundException|011000|No records were found to match the %fieldName% %fieldValue%
    specified in the request.|
    |InvalidAddressException|012000|There are no matches for the address details provided in the
    request.|

    Args:
        loc_id (str | Unset):
        locId (str | Unset):
        pots_interconnect (str | Unset):
        potsInterconnect (str | Unset):
        service_ref (str | Unset):
        serviceRef (str | Unset):
        customer_authority_date (datetime.date | datetime.datetime | Unset):
        customerAuthorityDate (datetime.date | datetime.datetime | Unset):
        site_restriction (GetSingleSiteSiteRestriction | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ServiceQualification
     """


    return sync_detailed(
        client=client,
loc_id=loc_id,
locId=locId,
pots_interconnect=pots_interconnect,
potsInterconnect=potsInterconnect,
service_ref=service_ref,
serviceRef=serviceRef,
customer_authority_date=customer_authority_date,
customerAuthorityDate=customerAuthorityDate,
site_restriction=site_restriction,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,
    potsInterconnect: str | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    serviceRef: str | Unset = UNSET,
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET,
    customerAuthorityDate: datetime.date | datetime.datetime | Unset = UNSET,
    site_restriction: GetSingleSiteSiteRestriction | Unset = UNSET,

) -> Response[Error | ServiceQualification]:
    """ Site Qualification query for a single NBN Location ID

     nbn's own single-site qualification, as Kinetix returns it and without a `result` wrapper. Response
    can include serviceability status, service class, primary access technology, bandwidth rates, new
    development charges and more.

    NBN error codes surfaced via the 400 response include:
    |Type|Code|Message|
    |---|---|---|
    |TechnicalException|000000|A technical error has occurred during the processing of the request.|
    |ValidationException|001000|The following mandatory field or fields are not provided - %field1%,
    %field2%, ....|
    |ValidationException|001001|Field length of %fieldName% is invalid, the length provided is
    %providedLengthOfField% but it should be %acceptedLengthOfField%|
    |ValidationException|001002|Invalid parameter combination- %parameter1% cannot be provided with
    %parameter2%, ...|
    |ValidationException|001004|Invalid parameter combination: %parameter1% cannot be provided with
    %parameter2% ...|
    |ValidationException|001005|The following field or fields should not be provided for this operation-
    %field1%, %field2%, ....|
    |ValidationException|001011|At least one of the following fields must be provided: %field1%,
    %field2% ....|
    |ValidationException|001012|The value for %field name% = %field value% is in an invalid format.|
    |ValidationException|001013|The value for %fieldname% is outside of the allowable range : %Date
    Range%|
    |ValidationException|001015|The value of %fieldname% %fieldvalue% is invalid.|
    |ValidationException|001207|Rejected - Invalid request. [%fieldname%]: [%field value%] is invalid.|
    |NotAllowedException|008000|The operation cannot be performed with the specified parameters:
    %parameter1%, %parameter2%, ....|
    |RecordNotFoundException|011000|No records were found to match the %fieldName% %fieldValue%
    specified in the request.|
    |InvalidAddressException|012000|There are no matches for the address details provided in the
    request.|

    Args:
        loc_id (str | Unset):
        locId (str | Unset):
        pots_interconnect (str | Unset):
        potsInterconnect (str | Unset):
        service_ref (str | Unset):
        serviceRef (str | Unset):
        customer_authority_date (datetime.date | datetime.datetime | Unset):
        customerAuthorityDate (datetime.date | datetime.datetime | Unset):
        site_restriction (GetSingleSiteSiteRestriction | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ServiceQualification]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
locId=locId,
pots_interconnect=pots_interconnect,
potsInterconnect=potsInterconnect,
service_ref=service_ref,
serviceRef=serviceRef,
customer_authority_date=customer_authority_date,
customerAuthorityDate=customerAuthorityDate,
site_restriction=site_restriction,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,
    pots_interconnect: str | Unset = UNSET,
    potsInterconnect: str | Unset = UNSET,
    service_ref: str | Unset = UNSET,
    serviceRef: str | Unset = UNSET,
    customer_authority_date: datetime.date | datetime.datetime | Unset = UNSET,
    customerAuthorityDate: datetime.date | datetime.datetime | Unset = UNSET,
    site_restriction: GetSingleSiteSiteRestriction | Unset = UNSET,

) -> Error | ServiceQualification | None:
    """ Site Qualification query for a single NBN Location ID

     nbn's own single-site qualification, as Kinetix returns it and without a `result` wrapper. Response
    can include serviceability status, service class, primary access technology, bandwidth rates, new
    development charges and more.

    NBN error codes surfaced via the 400 response include:
    |Type|Code|Message|
    |---|---|---|
    |TechnicalException|000000|A technical error has occurred during the processing of the request.|
    |ValidationException|001000|The following mandatory field or fields are not provided - %field1%,
    %field2%, ....|
    |ValidationException|001001|Field length of %fieldName% is invalid, the length provided is
    %providedLengthOfField% but it should be %acceptedLengthOfField%|
    |ValidationException|001002|Invalid parameter combination- %parameter1% cannot be provided with
    %parameter2%, ...|
    |ValidationException|001004|Invalid parameter combination: %parameter1% cannot be provided with
    %parameter2% ...|
    |ValidationException|001005|The following field or fields should not be provided for this operation-
    %field1%, %field2%, ....|
    |ValidationException|001011|At least one of the following fields must be provided: %field1%,
    %field2% ....|
    |ValidationException|001012|The value for %field name% = %field value% is in an invalid format.|
    |ValidationException|001013|The value for %fieldname% is outside of the allowable range : %Date
    Range%|
    |ValidationException|001015|The value of %fieldname% %fieldvalue% is invalid.|
    |ValidationException|001207|Rejected - Invalid request. [%fieldname%]: [%field value%] is invalid.|
    |NotAllowedException|008000|The operation cannot be performed with the specified parameters:
    %parameter1%, %parameter2%, ....|
    |RecordNotFoundException|011000|No records were found to match the %fieldName% %fieldValue%
    specified in the request.|
    |InvalidAddressException|012000|There are no matches for the address details provided in the
    request.|

    Args:
        loc_id (str | Unset):
        locId (str | Unset):
        pots_interconnect (str | Unset):
        potsInterconnect (str | Unset):
        service_ref (str | Unset):
        serviceRef (str | Unset):
        customer_authority_date (datetime.date | datetime.datetime | Unset):
        customerAuthorityDate (datetime.date | datetime.datetime | Unset):
        site_restriction (GetSingleSiteSiteRestriction | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ServiceQualification
     """


    return (await asyncio_detailed(
        client=client,
loc_id=loc_id,
locId=locId,
pots_interconnect=pots_interconnect,
potsInterconnect=potsInterconnect,
service_ref=service_ref,
serviceRef=serviceRef,
customer_authority_date=customer_authority_date,
customerAuthorityDate=customerAuthorityDate,
site_restriction=site_restriction,

    )).parsed
