from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.nbn_fibre_uplift_qualification import NbnFibreUpliftQualification
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["loc_id"] = loc_id

    params["locId"] = locId


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/service_qualification/fibre_uplift",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | NbnFibreUpliftQualification | None:
    if response.status_code == 200:
        response_200 = NbnFibreUpliftQualification.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | NbnFibreUpliftQualification]:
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

) -> Response[Error | NbnFibreUpliftQualification]:
    """ Fibre Uplift Site Qualification query

     Return information about the Fibre Uplift product available to an eligible location: nbn's own body,
    as Kinetix returns it and without a `result` wrapper. Its `siteRestriction` is one object, not a
    list.

    To be eligible, the $.siteRestriction.supportingTechnology.alternativeTechnology field in the single
    site qualification must be "Fibre"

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NbnFibreUpliftQualification]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
locId=locId,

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

) -> Error | NbnFibreUpliftQualification | None:
    """ Fibre Uplift Site Qualification query

     Return information about the Fibre Uplift product available to an eligible location: nbn's own body,
    as Kinetix returns it and without a `result` wrapper. Its `siteRestriction` is one object, not a
    list.

    To be eligible, the $.siteRestriction.supportingTechnology.alternativeTechnology field in the single
    site qualification must be "Fibre"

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NbnFibreUpliftQualification
     """


    return sync_detailed(
        client=client,
loc_id=loc_id,
locId=locId,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str | Unset = UNSET,
    locId: str | Unset = UNSET,

) -> Response[Error | NbnFibreUpliftQualification]:
    """ Fibre Uplift Site Qualification query

     Return information about the Fibre Uplift product available to an eligible location: nbn's own body,
    as Kinetix returns it and without a `result` wrapper. Its `siteRestriction` is one object, not a
    list.

    To be eligible, the $.siteRestriction.supportingTechnology.alternativeTechnology field in the single
    site qualification must be "Fibre"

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NbnFibreUpliftQualification]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
locId=locId,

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

) -> Error | NbnFibreUpliftQualification | None:
    """ Fibre Uplift Site Qualification query

     Return information about the Fibre Uplift product available to an eligible location: nbn's own body,
    as Kinetix returns it and without a `result` wrapper. Its `siteRestriction` is one object, not a
    list.

    To be eligible, the $.siteRestriction.supportingTechnology.alternativeTechnology field in the single
    site qualification must be "Fibre"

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NbnFibreUpliftQualification
     """


    return (await asyncio_detailed(
        client=client,
loc_id=loc_id,
locId=locId,

    )).parsed
