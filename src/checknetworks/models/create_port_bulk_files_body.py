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





T = TypeVar("T", bound="CreatePortBulkFilesBody")



@_attrs_define
class CreatePortBulkFilesBody:
    """ 
        Attributes:
            port_type (PortInRequestPortType):
            numbers (list[str]): The numbers to port, in E.164 or national form. One, except on `CatC`, and on `POST
                /ports/bulk`, which takes up to 50 mobile numbers. Example: ['0299990001'].
            trunk (str): The `sipUsername` of the trunk the numbers land on.
            emergency_address_id (UUID): The emergency address the numbers are listed at.
            end_user_name (str): The legal holder of the numbers with the losing provider.
            end_user_address (str):
            contact_name (str): Who we email about the port.
            contact_email (str):
            contact_type (PortInRequestContactType): `sp` the service provider, `cr` the customer's representative.
            losing_provider (str):  Example: Telstra.
            consents (PortInRequestConsents):
            end_user_abn (None | str | Unset):
            end_user (None | str | Unset): One of your end users, by its public number, that the port is for. It is not the
                legal holder, whom `endUserName` names. Each number the port brings in is tagged to them when it completes. A
                trunk or Residential Line that belongs to another end user is a 422 on `endUser`. So is a number that is not one
                of your end users, or an archived one. Example: 100042.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines and Teams Direct Routing services count as one kind, so a trunk
                and a line cannot share one either. A port in takes one too, kept for the port. The list's `externalRef` filter
                matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an SMS sender request
                when you ask for the sender. Send null to clear it. Null when none is set. Example: CUST-1042.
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
            account_number (str | Unset): Mobile postpaid only, and required there.
            date_of_birth (datetime.date | Unset): Mobile prepaid only, and required there.
            handset_will_stop_working (bool | Unset): Mobile only, and required there as `true`: the end user knows the
                number will stop working on the mobile phone it is in now. We record when you confirmed it, with your API key,
                as for the consents. Any other port type must not send it.
            authority_holder (PortInRequestAuthorityHolder | Unset): Send the port to the number's holder to give the
                Porting Authority, instead of giving it in `consents`. It works for any port but `Mob`. We save the port in
                `awaiting_authority` and email the holder a link on your end-user portal.
            recent_bill (File | Unset): The losing provider's most recent bill, PDF, up to 8 MB, covering every number. Not
                needed for a prepaid account. It is virus-scanned: a bill that fails the scan, or any bill while our scanner
                can't be reached, is a 422 on `recentBill` and no port is made.
     """

    port_type: PortInRequestPortType
    numbers: list[str]
    trunk: str
    emergency_address_id: UUID
    end_user_name: str
    end_user_address: str
    contact_name: str
    contact_email: str
    contact_type: PortInRequestContactType
    losing_provider: str
    consents: PortInRequestConsents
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
    authority_holder: PortInRequestAuthorityHolder | Unset = UNSET
    recent_bill: File | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.port_in_request_authority_holder import PortInRequestAuthorityHolder # noqa: PLC0415
        from ..models.port_in_request_consents import PortInRequestConsents # noqa: PLC0415
        port_type: str = self.port_type

        numbers = self.numbers



        trunk = self.trunk

        emergency_address_id = str(self.emergency_address_id)

        end_user_name = self.end_user_name

        end_user_address = self.end_user_address

        contact_name = self.contact_name

        contact_email = self.contact_email

        contact_type: str = self.contact_type

        losing_provider = self.losing_provider

        consents = self.consents.to_dict()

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
            "trunk": trunk,
            "emergencyAddressId": emergency_address_id,
            "endUserName": end_user_name,
            "endUserAddress": end_user_address,
            "contactName": contact_name,
            "contactEmail": contact_email,
            "contactType": contact_type,
            "losingProvider": losing_provider,
            "consents": consents,
        })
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
        if authority_holder is not UNSET:
            field_dict["authorityHolder"] = authority_holder
        if recent_bill is not UNSET:
            field_dict["recentBill"] = recent_bill

        return field_dict


    def to_multipart(self) -> types.RequestFiles:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.port_in_request_authority_holder import PortInRequestAuthorityHolder # noqa: PLC0415
        from ..models.port_in_request_consents import PortInRequestConsents # noqa: PLC0415
        files: types.RequestFiles = []

        files.append(("portType", (None, str(self.port_type).encode(), "text/plain")))



        for numbers_item_element in self.numbers:
            files.append(("numbers", (None, str(numbers_item_element).encode(), "text/plain")))




        files.append(("trunk", (None, str(self.trunk).encode(), "text/plain")))



        files.append(("emergencyAddressId", (None, str(self.emergency_address_id), "text/plain")))



        files.append(("endUserName", (None, str(self.end_user_name).encode(), "text/plain")))



        files.append(("endUserAddress", (None, str(self.end_user_address).encode(), "text/plain")))



        files.append(("contactName", (None, str(self.contact_name).encode(), "text/plain")))



        files.append(("contactEmail", (None, str(self.contact_email).encode(), "text/plain")))



        files.append(("contactType", (None, str(self.contact_type).encode(), "text/plain")))



        files.append(("losingProvider", (None, str(self.losing_provider).encode(), "text/plain")))



        files.append(("consents", (None, json.dumps( self.consents.to_dict()).encode(), "application/json")))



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
        d = dict(src_dict)
        port_type = check_port_in_request_port_type(d.pop("portType"))




        numbers = cast(list[str], d.pop("numbers"))


        trunk = d.pop("trunk")

        emergency_address_id = UUID(d.pop("emergencyAddressId"))




        end_user_name = d.pop("endUserName")

        end_user_address = d.pop("endUserAddress")

        contact_name = d.pop("contactName")

        contact_email = d.pop("contactEmail")

        contact_type = check_port_in_request_contact_type(d.pop("contactType"))




        losing_provider = d.pop("losingProvider")

        consents = PortInRequestConsents.from_dict(d.pop("consents"))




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




        create_port_bulk_files_body = cls(
            port_type=port_type,
            numbers=numbers,
            trunk=trunk,
            emergency_address_id=emergency_address_id,
            end_user_name=end_user_name,
            end_user_address=end_user_address,
            contact_name=contact_name,
            contact_email=contact_email,
            contact_type=contact_type,
            losing_provider=losing_provider,
            consents=consents,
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
            authority_holder=authority_holder,
            recent_bill=recent_bill,
        )


        create_port_bulk_files_body.additional_properties = d
        return create_port_bulk_files_body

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
