from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field
import json
from .. import types

from ..types import UNSET, Unset

from ..models.port_in_request_account_type import check_port_in_request_account_type
from ..models.port_in_request_account_type import PortInRequestAccountType
from ..models.port_in_request_contact_type import check_port_in_request_contact_type
from ..models.port_in_request_contact_type import PortInRequestContactType
from ..models.port_in_request_port_type import check_port_in_request_port_type
from ..models.port_in_request_port_type import PortInRequestPortType
from ..models.port_in_request_route_type_type_1 import check_port_in_request_route_type_type_1
from ..models.port_in_request_route_type_type_1 import PortInRequestRouteTypeType1
from ..models.port_in_request_route_type_type_2_type_1 import check_port_in_request_route_type_type_2_type_1
from ..models.port_in_request_route_type_type_2_type_1 import PortInRequestRouteTypeType2Type1
from ..models.port_in_request_route_type_type_3_type_1 import check_port_in_request_route_type_type_3_type_1
from ..models.port_in_request_route_type_type_3_type_1 import PortInRequestRouteTypeType3Type1
from ..types import File, FileTypes
from ..types import UNSET, Unset
from io import BytesIO
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.port_in_request_authority_holder import PortInRequestAuthorityHolder
  from ..models.port_in_request_consents import PortInRequestConsents
  from ..models.sms_choice_input_type_0 import SmsChoiceInputType0





T = TypeVar("T", bound="CreatePortFilesBody")



@_attrs_define
class CreatePortFilesBody:
    """ 
        Attributes:
            port_type (PortInRequestPortType):
            numbers (list[str]): The numbers to port, in E.164 or national form. One, except on `CatC`. Example:
                ['0299990001'].
            end_user_name (str): The legal holder of the numbers with the losing provider.
            end_user_address (str):
            contact_name (str): Who we email about the port.
            contact_email (str):
            contact_type (PortInRequestContactType): `sp` the service provider, `cr` the customer or their representative. A
                `cr` contact is emailed about the port's progress in your brand, and our own port emails go to your account's
                email address instead.
            losing_provider (str):  Example: Telstra.
            consents (PortInRequestConsents):
            route_type (None | PortInRequestRouteTypeType1 | PortInRequestRouteTypeType2Type1 |
                PortInRequestRouteTypeType3Type1 | Unset): Where calls go once the port completes. `trunk` sends them to the
                trunk. `redirect` forwards them to a number and `sip_address` sends them to a SIP address, both on the trunk the
                number is billed with. `disconnected` rings nowhere: callers hear that the number is disconnected until you
                route it. Change it with `PATCH /ports/{reference}` until the cutover starts. Default: 'trunk'.
            route_target (None | str | Unset): The forward number for `redirect`, or a `sip:`/`sips:` URI that is not a
                private address for `sip_address`.
            trunk (str | Unset): The `sipUsername` of the trunk or Residential Line the numbers land on. Required unless
                `routeType` is `disconnected`, which must leave it out.
            emergency_address_id (UUID | Unset): The emergency address the numbers are listed at. Required unless
                `routeType` is `disconnected`.
            sms_delivery (None | SmsChoiceInputType0 | Unset): Where a mobile number's inbound SMS go once it is live, with
                the fields and rules of `smsDelivery` on `PATCH /numbers/{number}`. We check it now, keep it, and set it on the
                number when it is live. Left out, or `method: null`, messages are received and stored but not forwarded. For
                Australian mobile numbers only: a method for any other number is a `422`.
            end_user_abn (None | str | Unset):
            end_user (None | str | Unset): One of your end users, by its public number, that the port is for. It is not the
                legal holder, whom `endUserName` names. Each number the port brings in is tagged to them when it completes. A
                trunk or Residential Line that belongs to another end user is a 422 on `endUser`. So is a number that is not one
                of your end users, or an archived one. Example: 100042.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | None | Unset): Your own key-value pairs, as `Metadata` describes them. The map you send
                replaces the one we hold. `{}` or null clears it.
            contact_number (None | str | Unset):
            preferred_cutover_on (datetime.date | None | Unset): The cutover date you would like, on a CAT A or inbound
                port. It is a business day (not a weekend or national public holiday) at least 5 business days from today for
                CAT A, or 2 for inbound, and within 90 days, in your account's time zone or the one you sent in `CN-Time-Zone`.
                The carriers set the real date. A CAT C port's date is chosen once the losing carrier approves it, so it is
                refused here. Send this or `cutoverAsap`; a port with neither is asked for one when the losing carrier confirms
                it.
            cutover_asap (bool | Unset): `true` to ask for the port to cut over as soon as possible, instead of on a
                `preferredCutoverOn` date. `false`, on a CAT C port only, to choose a date once the losing carrier approves the
                port, at least 7 business days out.
            account_type (PortInRequestAccountType | Unset): Mobile only, and required there.
            account_number (str | Unset): The customer's account number with the losing provider, as shown on the bill.
                Required on every port but a prepaid mobile one, which must not send it. Example: 7001234500.
            date_of_birth (datetime.date | Unset): Mobile prepaid only, and required there.
            handset_will_stop_working (bool | Unset): Mobile only, and required there as `true`: the end user knows the
                number will stop working on the mobile phone it is in now. We record when you confirmed it, with your API key,
                as for the consents. Any other port type must not send it.
            authority_on (datetime.date | Unset): The day the customer authorised the port, on your account's calendar.
                Required, unless `authorityHolder` is sent, which must leave it out: the date is then the day the holder
                confirms. It can't be in the future, or more than 60 days ago for a `Mob` port or 90 for any other. Example:
                2026-01-05.
            authority_holder (PortInRequestAuthorityHolder | Unset): Send the port to the number's holder to give the
                Porting Authority, instead of giving it in `consents`. It works for any port but `Mob`. We save the port in
                `awaiting_authority` and email the holder a link on your end-user portal.
            recent_bill (File | Unset): The losing provider's most recent bill, PDF, up to 8 MB. It is virus-scanned: a bill
                that fails the scan, or any bill while our scanner can't be reached, is a 422 on `recentBill` and no port is
                made. Send it again in a few minutes.
     """

    port_type: PortInRequestPortType
    numbers: list[str]
    end_user_name: str
    end_user_address: str
    contact_name: str
    contact_email: str
    contact_type: PortInRequestContactType
    losing_provider: str
    consents: PortInRequestConsents
    route_type: None | PortInRequestRouteTypeType1 | PortInRequestRouteTypeType2Type1 | PortInRequestRouteTypeType3Type1 | Unset = 'trunk'
    route_target: None | str | Unset = UNSET
    trunk: str | Unset = UNSET
    emergency_address_id: UUID | Unset = UNSET
    sms_delivery: None | SmsChoiceInputType0 | Unset = UNSET
    end_user_abn: None | str | Unset = UNSET
    end_user: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    contact_number: None | str | Unset = UNSET
    preferred_cutover_on: datetime.date | None | Unset = UNSET
    cutover_asap: bool | Unset = UNSET
    account_type: PortInRequestAccountType | Unset = UNSET
    account_number: str | Unset = UNSET
    date_of_birth: datetime.date | Unset = UNSET
    handset_will_stop_working: bool | Unset = UNSET
    authority_on: datetime.date | Unset = UNSET
    authority_holder: PortInRequestAuthorityHolder | Unset = UNSET
    recent_bill: File | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.port_in_request_authority_holder import PortInRequestAuthorityHolder # noqa: PLC0415
        from ..models.port_in_request_consents import PortInRequestConsents # noqa: PLC0415
        from ..models.sms_choice_input_type_0 import SmsChoiceInputType0 # noqa: PLC0415
        port_type: str = self.port_type

        numbers = self.numbers



        end_user_name = self.end_user_name

        end_user_address = self.end_user_address

        contact_name = self.contact_name

        contact_email = self.contact_email

        contact_type: str = self.contact_type

        losing_provider = self.losing_provider

        consents = self.consents.to_dict()

        route_type: None | str | Unset
        if isinstance(self.route_type, Unset):
            route_type = UNSET
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        elif isinstance(self.route_type, str):
            route_type = self.route_type
        else:
            route_type = self.route_type

        route_target: None | str | Unset
        if isinstance(self.route_target, Unset):
            route_target = UNSET
        else:
            route_target = self.route_target

        trunk = self.trunk

        emergency_address_id: str | Unset = UNSET
        if not isinstance(self.emergency_address_id, Unset):
            emergency_address_id = str(self.emergency_address_id)

        sms_delivery: dict[str, Any] | None | Unset
        if isinstance(self.sms_delivery, Unset):
            sms_delivery = UNSET
        elif isinstance(self.sms_delivery, SmsChoiceInputType0):
            sms_delivery = self.sms_delivery.to_dict()
        else:
            sms_delivery = self.sms_delivery

        end_user_abn: None | str | Unset
        if isinstance(self.end_user_abn, Unset):
            end_user_abn = UNSET
        else:
            end_user_abn = self.end_user_abn

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, Metadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        contact_number: None | str | Unset
        if isinstance(self.contact_number, Unset):
            contact_number = UNSET
        else:
            contact_number = self.contact_number

        preferred_cutover_on: None | str | Unset
        if isinstance(self.preferred_cutover_on, Unset):
            preferred_cutover_on = UNSET
        elif isinstance(self.preferred_cutover_on, datetime.date):
            preferred_cutover_on = self.preferred_cutover_on.isoformat()
        else:
            preferred_cutover_on = self.preferred_cutover_on

        cutover_asap = self.cutover_asap

        account_type: str | Unset = UNSET
        if not isinstance(self.account_type, Unset):
            account_type = self.account_type


        account_number = self.account_number

        date_of_birth: str | Unset = UNSET
        if not isinstance(self.date_of_birth, Unset):
            date_of_birth = self.date_of_birth.isoformat()

        handset_will_stop_working = self.handset_will_stop_working

        authority_on: str | Unset = UNSET
        if not isinstance(self.authority_on, Unset):
            authority_on = self.authority_on.isoformat()

        authority_holder: dict[str, Any] | Unset = UNSET
        if not isinstance(self.authority_holder, Unset):
            authority_holder = self.authority_holder.to_dict()

        recent_bill: FileTypes | Unset = UNSET
        if not isinstance(self.recent_bill, Unset):
            recent_bill = self.recent_bill.to_tuple()



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "portType": port_type,
            "numbers": numbers,
            "endUserName": end_user_name,
            "endUserAddress": end_user_address,
            "contactName": contact_name,
            "contactEmail": contact_email,
            "contactType": contact_type,
            "losingProvider": losing_provider,
            "consents": consents,
        })
        if route_type is not UNSET:
            field_dict["routeType"] = route_type
        if route_target is not UNSET:
            field_dict["routeTarget"] = route_target
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if emergency_address_id is not UNSET:
            field_dict["emergencyAddressId"] = emergency_address_id
        if sms_delivery is not UNSET:
            field_dict["smsDelivery"] = sms_delivery
        if end_user_abn is not UNSET:
            field_dict["endUserAbn"] = end_user_abn
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if contact_number is not UNSET:
            field_dict["contactNumber"] = contact_number
        if preferred_cutover_on is not UNSET:
            field_dict["preferredCutoverOn"] = preferred_cutover_on
        if cutover_asap is not UNSET:
            field_dict["cutoverAsap"] = cutover_asap
        if account_type is not UNSET:
            field_dict["accountType"] = account_type
        if account_number is not UNSET:
            field_dict["accountNumber"] = account_number
        if date_of_birth is not UNSET:
            field_dict["dateOfBirth"] = date_of_birth
        if handset_will_stop_working is not UNSET:
            field_dict["handsetWillStopWorking"] = handset_will_stop_working
        if authority_on is not UNSET:
            field_dict["authorityOn"] = authority_on
        if authority_holder is not UNSET:
            field_dict["authorityHolder"] = authority_holder
        if recent_bill is not UNSET:
            field_dict["recentBill"] = recent_bill

        return field_dict


    def to_multipart(self) -> types.RequestFiles:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.port_in_request_authority_holder import PortInRequestAuthorityHolder # noqa: PLC0415
        from ..models.port_in_request_consents import PortInRequestConsents # noqa: PLC0415
        from ..models.sms_choice_input_type_0 import SmsChoiceInputType0 # noqa: PLC0415
        files: types.RequestFiles = []

        files.append(("portType", (None, str(self.port_type).encode(), "text/plain")))



        for numbers_item_element in self.numbers:
            files.append(("numbers", (None, str(numbers_item_element).encode(), "text/plain")))




        files.append(("endUserName", (None, str(self.end_user_name).encode(), "text/plain")))



        files.append(("endUserAddress", (None, str(self.end_user_address).encode(), "text/plain")))



        files.append(("contactName", (None, str(self.contact_name).encode(), "text/plain")))



        files.append(("contactEmail", (None, str(self.contact_email).encode(), "text/plain")))



        files.append(("contactType", (None, str(self.contact_type).encode(), "text/plain")))



        files.append(("losingProvider", (None, str(self.losing_provider).encode(), "text/plain")))



        files.append(("consents", (None, json.dumps( self.consents.to_dict()).encode(), "application/json")))



        if not isinstance(self.route_type, Unset):
            if self.route_type is None:

                files.append(("routeType", (None, str(self.route_type).encode(), "text/plain")))
            elif isinstance(self.route_type, str):

                files.append(("routeType", (None, str(self.route_type).encode(), "text/plain")))
            elif isinstance(self.route_type, str):

                files.append(("routeType", (None, str(self.route_type).encode(), "text/plain")))
            else:
                files.append(("routeType", (None, str(self.route_type).encode(), "text/plain")))


        if not isinstance(self.route_target, Unset):
            if isinstance(self.route_target, str):

                files.append(("routeTarget", (None, str(self.route_target).encode(), "text/plain")))
            else:
                files.append(("routeTarget", (None, str(self.route_target).encode(), "text/plain")))


        if not isinstance(self.trunk, Unset):
            files.append(("trunk", (None, str(self.trunk).encode(), "text/plain")))



        if not isinstance(self.emergency_address_id, Unset):
            files.append(("emergencyAddressId", (None, str(self.emergency_address_id), "text/plain")))



        if not isinstance(self.sms_delivery, Unset):
            if isinstance(self.sms_delivery, SmsChoiceInputType0):

                files.append(("smsDelivery", (None, json.dumps( self.sms_delivery.to_dict()).encode(), "application/json")))
            else:
                files.append(("smsDelivery", (None, str(self.sms_delivery).encode(), "text/plain")))


        if not isinstance(self.end_user_abn, Unset):
            if isinstance(self.end_user_abn, str):

                files.append(("endUserAbn", (None, str(self.end_user_abn).encode(), "text/plain")))
            else:
                files.append(("endUserAbn", (None, str(self.end_user_abn).encode(), "text/plain")))


        if not isinstance(self.end_user, Unset):
            if isinstance(self.end_user, str):

                files.append(("endUser", (None, str(self.end_user).encode(), "text/plain")))
            else:
                files.append(("endUser", (None, str(self.end_user).encode(), "text/plain")))


        if not isinstance(self.external_ref, Unset):
            if isinstance(self.external_ref, str):

                files.append(("externalRef", (None, str(self.external_ref).encode(), "text/plain")))
            else:
                files.append(("externalRef", (None, str(self.external_ref).encode(), "text/plain")))


        if not isinstance(self.metadata, Unset):
            if isinstance(self.metadata, Metadata):

                files.append(("metadata", (None, json.dumps( self.metadata.to_dict()).encode(), "application/json")))
            else:
                files.append(("metadata", (None, str(self.metadata).encode(), "text/plain")))


        if not isinstance(self.contact_number, Unset):
            if isinstance(self.contact_number, str):

                files.append(("contactNumber", (None, str(self.contact_number).encode(), "text/plain")))
            else:
                files.append(("contactNumber", (None, str(self.contact_number).encode(), "text/plain")))


        if not isinstance(self.preferred_cutover_on, Unset):
            if isinstance(self.preferred_cutover_on, datetime.date):

                files.append(("preferredCutoverOn", (None, self.preferred_cutover_on.isoformat().encode(), "text/plain")))
            else:
                files.append(("preferredCutoverOn", (None, str(self.preferred_cutover_on).encode(), "text/plain")))


        if not isinstance(self.cutover_asap, Unset):
            files.append(("cutoverAsap", (None, str(self.cutover_asap).encode(), "text/plain")))



        if not isinstance(self.account_type, Unset):
            files.append(("accountType", (None, str(self.account_type).encode(), "text/plain")))



        if not isinstance(self.account_number, Unset):
            files.append(("accountNumber", (None, str(self.account_number).encode(), "text/plain")))



        if not isinstance(self.date_of_birth, Unset):
            files.append(("dateOfBirth", (None, self.date_of_birth.isoformat().encode(), "text/plain")))



        if not isinstance(self.handset_will_stop_working, Unset):
            files.append(("handsetWillStopWorking", (None, str(self.handset_will_stop_working).encode(), "text/plain")))



        if not isinstance(self.authority_on, Unset):
            files.append(("authorityOn", (None, self.authority_on.isoformat().encode(), "text/plain")))



        if not isinstance(self.authority_holder, Unset):
            files.append(("authorityHolder", (None, json.dumps( self.authority_holder.to_dict()).encode(), "application/json")))



        if not isinstance(self.recent_bill, Unset):
            files.append(("recentBill", self.recent_bill.to_tuple()))




        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))



        return files


    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.port_in_request_authority_holder import PortInRequestAuthorityHolder # noqa: PLC0415
        from ..models.port_in_request_consents import PortInRequestConsents # noqa: PLC0415
        from ..models.sms_choice_input_type_0 import SmsChoiceInputType0 # noqa: PLC0415
        d = dict(src_dict)
        port_type = check_port_in_request_port_type(d.pop("portType"))




        numbers = cast(list[str], d.pop("numbers"))


        end_user_name = d.pop("endUserName")

        end_user_address = d.pop("endUserAddress")

        contact_name = d.pop("contactName")

        contact_email = d.pop("contactEmail")

        contact_type = check_port_in_request_contact_type(d.pop("contactType"))




        losing_provider = d.pop("losingProvider")

        consents = PortInRequestConsents.from_dict(d.pop("consents"))




        def _parse_route_type(data: object) -> None | PortInRequestRouteTypeType1 | PortInRequestRouteTypeType2Type1 | PortInRequestRouteTypeType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_1 = check_port_in_request_route_type_type_1(data)



                return route_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_2_type_1 = check_port_in_request_route_type_type_2_type_1(data)



                return route_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_type_3_type_1 = check_port_in_request_route_type_type_3_type_1(data)



                return route_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PortInRequestRouteTypeType1 | PortInRequestRouteTypeType2Type1 | PortInRequestRouteTypeType3Type1 | Unset, data)

        route_type = _parse_route_type(d.pop("routeType", UNSET))


        def _parse_route_target(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route_target = _parse_route_target(d.pop("routeTarget", UNSET))


        trunk = d.pop("trunk", UNSET)

        _emergency_address_id = d.pop("emergencyAddressId", UNSET)
        emergency_address_id: UUID | Unset
        if isinstance(_emergency_address_id,  Unset):
            emergency_address_id = UNSET
        else:
            emergency_address_id = UUID(_emergency_address_id)




        def _parse_sms_delivery(data: object) -> None | SmsChoiceInputType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_sms_choice_input_type_0 = SmsChoiceInputType0.from_dict(data)



                return componentsschemas_sms_choice_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsChoiceInputType0 | Unset, data)

        sms_delivery = _parse_sms_delivery(d.pop("smsDelivery", UNSET))


        def _parse_end_user_abn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_abn = _parse_end_user_abn(d.pop("endUserAbn", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        def _parse_metadata(data: object) -> Metadata | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_metadata_input_type_0 = Metadata.from_dict(data)



                return componentsschemas_metadata_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Metadata | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))


        def _parse_contact_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_number = _parse_contact_number(d.pop("contactNumber", UNSET))


        def _parse_preferred_cutover_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                preferred_cutover_on_type_0 = datetime.date.fromisoformat(data)



                return preferred_cutover_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        preferred_cutover_on = _parse_preferred_cutover_on(d.pop("preferredCutoverOn", UNSET))


        cutover_asap = d.pop("cutoverAsap", UNSET)

        _account_type = d.pop("accountType", UNSET)
        account_type: PortInRequestAccountType | Unset
        if isinstance(_account_type,  Unset):
            account_type = UNSET
        else:
            account_type = check_port_in_request_account_type(_account_type)




        account_number = d.pop("accountNumber", UNSET)

        _date_of_birth = d.pop("dateOfBirth", UNSET)
        date_of_birth: datetime.date | Unset
        if isinstance(_date_of_birth,  Unset):
            date_of_birth = UNSET
        else:
            date_of_birth = datetime.date.fromisoformat(_date_of_birth)




        handset_will_stop_working = d.pop("handsetWillStopWorking", UNSET)

        _authority_on = d.pop("authorityOn", UNSET)
        authority_on: datetime.date | Unset
        if isinstance(_authority_on,  Unset):
            authority_on = UNSET
        else:
            authority_on = datetime.date.fromisoformat(_authority_on)




        _authority_holder = d.pop("authorityHolder", UNSET)
        authority_holder: PortInRequestAuthorityHolder | Unset
        if isinstance(_authority_holder,  Unset):
            authority_holder = UNSET
        else:
            authority_holder = PortInRequestAuthorityHolder.from_dict(_authority_holder)




        _recent_bill = d.pop("recentBill", UNSET)
        recent_bill: File | Unset
        if isinstance(_recent_bill,  Unset):
            recent_bill = UNSET
        else:
            recent_bill = File(
             payload = BytesIO(_recent_bill)
        )




        create_port_files_body = cls(
            port_type=port_type,
            numbers=numbers,
            end_user_name=end_user_name,
            end_user_address=end_user_address,
            contact_name=contact_name,
            contact_email=contact_email,
            contact_type=contact_type,
            losing_provider=losing_provider,
            consents=consents,
            route_type=route_type,
            route_target=route_target,
            trunk=trunk,
            emergency_address_id=emergency_address_id,
            sms_delivery=sms_delivery,
            end_user_abn=end_user_abn,
            end_user=end_user,
            external_ref=external_ref,
            metadata=metadata,
            contact_number=contact_number,
            preferred_cutover_on=preferred_cutover_on,
            cutover_asap=cutover_asap,
            account_type=account_type,
            account_number=account_number,
            date_of_birth=date_of_birth,
            handset_will_stop_working=handset_will_stop_working,
            authority_on=authority_on,
            authority_holder=authority_holder,
            recent_bill=recent_bill,
        )


        create_port_files_body.additional_properties = d
        return create_port_files_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
