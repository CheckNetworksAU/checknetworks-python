from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.residential_line_country import check_residential_line_country
from ..models.residential_line_country import ResidentialLineCountry
from ..models.residential_line_default_state_type_1 import check_residential_line_default_state_type_1
from ..models.residential_line_default_state_type_1 import ResidentialLineDefaultStateType1
from ..models.residential_line_default_state_type_2_type_1 import check_residential_line_default_state_type_2_type_1
from ..models.residential_line_default_state_type_2_type_1 import ResidentialLineDefaultStateType2Type1
from ..models.residential_line_default_state_type_3_type_1 import check_residential_line_default_state_type_3_type_1
from ..models.residential_line_default_state_type_3_type_1 import ResidentialLineDefaultStateType3Type1
from ..models.residential_line_plan import check_residential_line_plan
from ..models.residential_line_plan import ResidentialLinePlan
from ..models.residential_line_status import check_residential_line_status
from ..models.residential_line_status import ResidentialLineStatus
from ..models.residential_line_suspended_by_type_1 import check_residential_line_suspended_by_type_1
from ..models.residential_line_suspended_by_type_1 import ResidentialLineSuspendedByType1
from ..models.residential_line_suspended_by_type_2_type_1 import check_residential_line_suspended_by_type_2_type_1
from ..models.residential_line_suspended_by_type_2_type_1 import ResidentialLineSuspendedByType2Type1
from ..models.residential_line_suspended_by_type_3_type_1 import check_residential_line_suspended_by_type_3_type_1
from ..models.residential_line_suspended_by_type_3_type_1 import ResidentialLineSuspendedByType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.connection_details import ConnectionDetails
  from ..models.metadata import Metadata





T = TypeVar("T", bound="CreateResidentialLineResponse201Result")



@_attrs_define
class CreateResidentialLineResponse201Result:
    """ 
        Attributes:
            name (str): A friendly name for the line. Example: Smith Home Line.
            username (str): The line's SIP username, which its phone registers with. It is the line's identifier. Every
                `/residential-lines/{username}` endpoint addresses the line by this value. Call records and numbers name it in
                their `trunk` field with `trunkType: residentialLine`. Example: r800321-3fa9c1.
            connection (ConnectionDetails): What a PBX, ATA or phone needs to connect to a trunk or Residential Line, as the
                portal's Trunk Configuration panel shows it.
            plan (ResidentialLinePlan): The line's plan. `payg` meters calls. `ultimate` includes Australian calls to
                landlines and mobiles, for a higher monthly price.
            status (ResidentialLineStatus): The line's status. A suspended line makes and receives no calls, except 000 and
                an emergency callback within the hour. It keeps billing. See `suspendedBy`. A line you cancel answers 404 from
                then on. A line we cancel still reads, as `cancelled`, and every change to it answers 422.
            numbers (list[str]): The line's live numbers, E.164 digits without the `+`.
            awaiting_number (bool): True while the line has no live number. It bills from the day it is ordered, but it
                cannot make or receive calls until its number is ordered. The portal's Residential Lines list shows this as
                Awaiting Number.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | Unset): Your own key-value pairs on this object. You can set at most 20 keys. Each key can
                be up to 40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send
                them back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or
                null to clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            sip_domain (None | str | Unset): The SIP domain the line's phone registers to. Example: res.checknetworks.tel.
            product_sku (None | str | Unset): The product the line's plan bills against. Your price for it is the row with
                this `productSku` on `GET /account/pricing`. Null only while we have no product set up for the plan. Example:
                BUND_RES_PAYG.
            suspended_by (None | ResidentialLineSuspendedByType1 | ResidentialLineSuspendedByType2Type1 |
                ResidentialLineSuspendedByType3Type1 | Unset): Who suspended the line, while `status` is `suspended`. `account`
                means you did, in the portal or with `POST /residential-lines/{username}/suspend`. You can resume it.
                `checkNetworks` means we placed a hold, for example for non-payment, or we suspended its end user. Only we lift
                it, and `POST /residential-lines/{username}/resume` answers 409. Null when the line is not suspended.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user (None | str | Unset): The end user this line is for, by its public number. Null for a line that is your
                own. Example: 100042.
            numbers_routed_here (list[str] | Unset): The numbers in `numbers` whose route sends calls to this line. A number
                can be on the line, and billed there, while it is routed somewhere else. If this is empty while `numbers` is
                not, no call reaches the line.
            default_caller_id (None | str | Unset): The number the line presents on outbound calls. It is always one of the
                line's own `numbers`. We set it when the line's first number lands on the line, and it is null until then. To
                present another number, change the line's number with `number` on `PATCH /residential-lines/{username}`. The
                caller ID follows it.
            force_private_cli (bool | Unset): Whether every outbound call presents as Private, whatever the phone sends.
            default_state (None | ResidentialLineDefaultStateType1 | ResidentialLineDefaultStateType2Type1 |
                ResidentialLineDefaultStateType3Type1 | Unset): The line's default state, which allows 8-digit local dialling.
                Null when none is set.
            country (ResidentialLineCountry | Unset): The line's country, as an ISO 3166 code. It decides how a number
                dialled on the line is read and which numbers are emergency calls. Every line is `AU` today. Example: AU.
            recording_enabled (bool | Unset): Whether every call on the line is recorded, a paid add-on. Turn it on or off
                with `recordingEnabled` on `PATCH /residential-lines/{username}`.
            created_at (datetime.datetime | None | Unset):
            sip_password (str | Unset): The line's SIP password. Shown only in this response.
            emergency_address_id (UUID | Unset): The address sent, to order the line's number against.
     """

    name: str
    username: str
    connection: ConnectionDetails
    plan: ResidentialLinePlan
    status: ResidentialLineStatus
    numbers: list[str]
    awaiting_number: bool
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    sip_domain: None | str | Unset = UNSET
    product_sku: None | str | Unset = UNSET
    suspended_by: None | ResidentialLineSuspendedByType1 | ResidentialLineSuspendedByType2Type1 | ResidentialLineSuspendedByType3Type1 | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    end_user: None | str | Unset = UNSET
    numbers_routed_here: list[str] | Unset = UNSET
    default_caller_id: None | str | Unset = UNSET
    force_private_cli: bool | Unset = UNSET
    default_state: None | ResidentialLineDefaultStateType1 | ResidentialLineDefaultStateType2Type1 | ResidentialLineDefaultStateType3Type1 | Unset = UNSET
    country: ResidentialLineCountry | Unset = UNSET
    recording_enabled: bool | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    sip_password: str | Unset = UNSET
    emergency_address_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.connection_details import ConnectionDetails # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        name = self.name

        username = self.username

        connection = self.connection.to_dict()

        plan: str = self.plan

        status: str = self.status

        numbers = self.numbers



        awaiting_number = self.awaiting_number

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        sip_domain: None | str | Unset
        if isinstance(self.sip_domain, Unset):
            sip_domain = UNSET
        else:
            sip_domain = self.sip_domain

        product_sku: None | str | Unset
        if isinstance(self.product_sku, Unset):
            product_sku = UNSET
        else:
            product_sku = self.product_sku

        suspended_by: None | str | Unset
        if isinstance(self.suspended_by, Unset):
            suspended_by = UNSET
        elif isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        elif isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        elif isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        else:
            suspended_by = self.suspended_by

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        numbers_routed_here: list[str] | Unset = UNSET
        if not isinstance(self.numbers_routed_here, Unset):
            numbers_routed_here = self.numbers_routed_here



        default_caller_id: None | str | Unset
        if isinstance(self.default_caller_id, Unset):
            default_caller_id = UNSET
        else:
            default_caller_id = self.default_caller_id

        force_private_cli = self.force_private_cli

        default_state: None | str | Unset
        if isinstance(self.default_state, Unset):
            default_state = UNSET
        elif isinstance(self.default_state, str):
            default_state = self.default_state
        elif isinstance(self.default_state, str):
            default_state = self.default_state
        elif isinstance(self.default_state, str):
            default_state = self.default_state
        else:
            default_state = self.default_state

        country: str | Unset = UNSET
        if not isinstance(self.country, Unset):
            country = self.country


        recording_enabled = self.recording_enabled

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        sip_password = self.sip_password

        emergency_address_id: str | Unset = UNSET
        if not isinstance(self.emergency_address_id, Unset):
            emergency_address_id = str(self.emergency_address_id)


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "username": username,
            "connection": connection,
            "plan": plan,
            "status": status,
            "numbers": numbers,
            "awaitingNumber": awaiting_number,
        })
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if sip_domain is not UNSET:
            field_dict["sipDomain"] = sip_domain
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if suspended_by is not UNSET:
            field_dict["suspendedBy"] = suspended_by
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if numbers_routed_here is not UNSET:
            field_dict["numbersRoutedHere"] = numbers_routed_here
        if default_caller_id is not UNSET:
            field_dict["defaultCallerId"] = default_caller_id
        if force_private_cli is not UNSET:
            field_dict["forcePrivateCli"] = force_private_cli
        if default_state is not UNSET:
            field_dict["defaultState"] = default_state
        if country is not UNSET:
            field_dict["country"] = country
        if recording_enabled is not UNSET:
            field_dict["recordingEnabled"] = recording_enabled
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if sip_password is not UNSET:
            field_dict["sipPassword"] = sip_password
        if emergency_address_id is not UNSET:
            field_dict["emergencyAddressId"] = emergency_address_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_details import ConnectionDetails # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name")

        username = d.pop("username")

        connection = ConnectionDetails.from_dict(d.pop("connection"))




        plan = check_residential_line_plan(d.pop("plan"))




        status = check_residential_line_status(d.pop("status"))




        numbers = cast(list[str], d.pop("numbers"))


        awaiting_number = d.pop("awaitingNumber")

        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata,  Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)




        def _parse_sip_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sip_domain = _parse_sip_domain(d.pop("sipDomain", UNSET))


        def _parse_product_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_sku = _parse_product_sku(d.pop("productSku", UNSET))


        def _parse_suspended_by(data: object) -> None | ResidentialLineSuspendedByType1 | ResidentialLineSuspendedByType2Type1 | ResidentialLineSuspendedByType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_1 = check_residential_line_suspended_by_type_1(data)



                return suspended_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_2_type_1 = check_residential_line_suspended_by_type_2_type_1(data)



                return suspended_by_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_3_type_1 = check_residential_line_suspended_by_type_3_type_1(data)



                return suspended_by_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ResidentialLineSuspendedByType1 | ResidentialLineSuspendedByType2Type1 | ResidentialLineSuspendedByType3Type1 | Unset, data)

        suspended_by = _parse_suspended_by(d.pop("suspendedBy", UNSET))


        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_brand_id_type_0 = UUID(data)



                return componentsschemas_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        numbers_routed_here = cast(list[str], d.pop("numbersRoutedHere", UNSET))


        def _parse_default_caller_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_caller_id = _parse_default_caller_id(d.pop("defaultCallerId", UNSET))


        force_private_cli = d.pop("forcePrivateCli", UNSET)

        def _parse_default_state(data: object) -> None | ResidentialLineDefaultStateType1 | ResidentialLineDefaultStateType2Type1 | ResidentialLineDefaultStateType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_1 = check_residential_line_default_state_type_1(data)



                return default_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_2_type_1 = check_residential_line_default_state_type_2_type_1(data)



                return default_state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_state_type_3_type_1 = check_residential_line_default_state_type_3_type_1(data)



                return default_state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ResidentialLineDefaultStateType1 | ResidentialLineDefaultStateType2Type1 | ResidentialLineDefaultStateType3Type1 | Unset, data)

        default_state = _parse_default_state(d.pop("defaultState", UNSET))


        _country = d.pop("country", UNSET)
        country: ResidentialLineCountry | Unset
        if isinstance(_country,  Unset):
            country = UNSET
        else:
            country = check_residential_line_country(_country)




        recording_enabled = d.pop("recordingEnabled", UNSET)

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        sip_password = d.pop("sipPassword", UNSET)

        _emergency_address_id = d.pop("emergencyAddressId", UNSET)
        emergency_address_id: UUID | Unset
        if isinstance(_emergency_address_id,  Unset):
            emergency_address_id = UNSET
        else:
            emergency_address_id = UUID(_emergency_address_id)




        create_residential_line_response_201_result = cls(
            name=name,
            username=username,
            connection=connection,
            plan=plan,
            status=status,
            numbers=numbers,
            awaiting_number=awaiting_number,
            external_ref=external_ref,
            metadata=metadata,
            sip_domain=sip_domain,
            product_sku=product_sku,
            suspended_by=suspended_by,
            brand=brand,
            end_user=end_user,
            numbers_routed_here=numbers_routed_here,
            default_caller_id=default_caller_id,
            force_private_cli=force_private_cli,
            default_state=default_state,
            country=country,
            recording_enabled=recording_enabled,
            created_at=created_at,
            sip_password=sip_password,
            emergency_address_id=emergency_address_id,
        )


        create_residential_line_response_201_result.additional_properties = d
        return create_residential_line_response_201_result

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
