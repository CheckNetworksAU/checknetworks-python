from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_enterprise_ethernet_order_body_bandwidth import check_create_enterprise_ethernet_order_body_bandwidth
from ..models.create_enterprise_ethernet_order_body_bandwidth import CreateEnterpriseEthernetOrderBodyBandwidth
from ..models.create_enterprise_ethernet_order_body_class_of_service import check_create_enterprise_ethernet_order_body_class_of_service
from ..models.create_enterprise_ethernet_order_body_class_of_service import CreateEnterpriseEthernetOrderBodyClassOfService
from ..models.create_enterprise_ethernet_order_body_interface_type import check_create_enterprise_ethernet_order_body_interface_type
from ..models.create_enterprise_ethernet_order_body_interface_type import CreateEnterpriseEthernetOrderBodyInterfaceType
from ..models.create_enterprise_ethernet_order_body_mounting import check_create_enterprise_ethernet_order_body_mounting
from ..models.create_enterprise_ethernet_order_body_mounting import CreateEnterpriseEthernetOrderBodyMounting
from ..models.create_enterprise_ethernet_order_body_power_supply_1 import check_create_enterprise_ethernet_order_body_power_supply_1
from ..models.create_enterprise_ethernet_order_body_power_supply_1 import CreateEnterpriseEthernetOrderBodyPowerSupply1
from ..models.create_enterprise_ethernet_order_body_power_supply_2_type_1 import check_create_enterprise_ethernet_order_body_power_supply_2_type_1
from ..models.create_enterprise_ethernet_order_body_power_supply_2_type_1 import CreateEnterpriseEthernetOrderBodyPowerSupply2Type1
from ..models.create_enterprise_ethernet_order_body_power_supply_2_type_2_type_1 import check_create_enterprise_ethernet_order_body_power_supply_2_type_2_type_1
from ..models.create_enterprise_ethernet_order_body_power_supply_2_type_2_type_1 import CreateEnterpriseEthernetOrderBodyPowerSupply2Type2Type1
from ..models.create_enterprise_ethernet_order_body_power_supply_2_type_3_type_1 import check_create_enterprise_ethernet_order_body_power_supply_2_type_3_type_1
from ..models.create_enterprise_ethernet_order_body_power_supply_2_type_3_type_1 import CreateEnterpriseEthernetOrderBodyPowerSupply2Type3Type1
from ..models.create_enterprise_ethernet_order_body_restoration_sla import check_create_enterprise_ethernet_order_body_restoration_sla
from ..models.create_enterprise_ethernet_order_body_restoration_sla import CreateEnterpriseEthernetOrderBodyRestorationSla
from ..models.create_enterprise_ethernet_order_body_term import check_create_enterprise_ethernet_order_body_term
from ..models.create_enterprise_ethernet_order_body_term import CreateEnterpriseEthernetOrderBodyTerm
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_enterprise_ethernet_order_body_site_access import CreateEnterpriseEthernetOrderBodySiteAccess
  from ..models.create_enterprise_ethernet_order_body_site_contact import CreateEnterpriseEthernetOrderBodySiteContact
  from ..models.metadata import Metadata





T = TypeVar("T", bound="CreateEnterpriseEthernetOrderBody")



@_attrs_define
class CreateEnterpriseEthernetOrderBody:
    """ 
        Attributes:
            quote_id (str): One of your in-date quotes for the premises, from `GET /nbn/quotes`. Example: EEQ-0003442570.
            loc_id (str): The premises' NBN location id. The quote must be for it. Example: LOC000123456789.
            end_user (str): The business end user the service is for, by its public number. Example: 100042.
            class_of_service (CreateEnterpriseEthernetOrderBodyClassOfService):
            bandwidth (CreateEnterpriseEthernetOrderBodyBandwidth): In Mbps.
            term (CreateEnterpriseEthernetOrderBodyTerm): The contract term, in months.
            restoration_sla (CreateEnterpriseEthernetOrderBodyRestorationSla):
            mounting (CreateEnterpriseEthernetOrderBodyMounting): The preferred mounting of the carrier's device.
            power_supply_1 (CreateEnterpriseEthernetOrderBodyPowerSupply1):
            interface_type (CreateEnterpriseEthernetOrderBodyInterfaceType): The handoff, copper or fibre.
            site_contact (CreateEnterpriseEthernetOrderBodySiteContact):
            power_supply_2 (CreateEnterpriseEthernetOrderBodyPowerSupply2Type1 |
                CreateEnterpriseEthernetOrderBodyPowerSupply2Type2Type1 |
                CreateEnterpriseEthernetOrderBodyPowerSupply2Type3Type1 | None | Unset): Leave it out when no second supply is
                needed.
            site_access (CreateEnterpriseEthernetOrderBodySiteAccess | Unset):
            order_reference (None | str | Unset): Your own reference for the order.
            notes (None | str | Unset):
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
     """

    quote_id: str
    loc_id: str
    end_user: str
    class_of_service: CreateEnterpriseEthernetOrderBodyClassOfService
    bandwidth: CreateEnterpriseEthernetOrderBodyBandwidth
    term: CreateEnterpriseEthernetOrderBodyTerm
    restoration_sla: CreateEnterpriseEthernetOrderBodyRestorationSla
    mounting: CreateEnterpriseEthernetOrderBodyMounting
    power_supply_1: CreateEnterpriseEthernetOrderBodyPowerSupply1
    interface_type: CreateEnterpriseEthernetOrderBodyInterfaceType
    site_contact: CreateEnterpriseEthernetOrderBodySiteContact
    power_supply_2: CreateEnterpriseEthernetOrderBodyPowerSupply2Type1 | CreateEnterpriseEthernetOrderBodyPowerSupply2Type2Type1 | CreateEnterpriseEthernetOrderBodyPowerSupply2Type3Type1 | None | Unset = UNSET
    site_access: CreateEnterpriseEthernetOrderBodySiteAccess | Unset = UNSET
    order_reference: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_enterprise_ethernet_order_body_site_access import CreateEnterpriseEthernetOrderBodySiteAccess # noqa: PLC0415
        from ..models.create_enterprise_ethernet_order_body_site_contact import CreateEnterpriseEthernetOrderBodySiteContact # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        quote_id = self.quote_id

        loc_id = self.loc_id

        end_user = self.end_user

        class_of_service: str = self.class_of_service

        bandwidth: int = self.bandwidth

        term: int = self.term

        restoration_sla: str = self.restoration_sla

        mounting: str = self.mounting

        power_supply_1: str = self.power_supply_1

        interface_type: str = self.interface_type

        site_contact = self.site_contact.to_dict()

        power_supply_2: None | str | Unset
        if isinstance(self.power_supply_2, Unset):
            power_supply_2 = UNSET
        elif isinstance(self.power_supply_2, str):
            power_supply_2 = self.power_supply_2
        elif isinstance(self.power_supply_2, str):
            power_supply_2 = self.power_supply_2
        elif isinstance(self.power_supply_2, str):
            power_supply_2 = self.power_supply_2
        else:
            power_supply_2 = self.power_supply_2

        site_access: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site_access, Unset):
            site_access = self.site_access.to_dict()

        order_reference: None | str | Unset
        if isinstance(self.order_reference, Unset):
            order_reference = UNSET
        else:
            order_reference = self.order_reference

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "quoteId": quote_id,
            "locId": loc_id,
            "endUser": end_user,
            "classOfService": class_of_service,
            "bandwidth": bandwidth,
            "term": term,
            "restorationSla": restoration_sla,
            "mounting": mounting,
            "powerSupply1": power_supply_1,
            "interfaceType": interface_type,
            "siteContact": site_contact,
        })
        if power_supply_2 is not UNSET:
            field_dict["powerSupply2"] = power_supply_2
        if site_access is not UNSET:
            field_dict["siteAccess"] = site_access
        if order_reference is not UNSET:
            field_dict["orderReference"] = order_reference
        if notes is not UNSET:
            field_dict["notes"] = notes
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_enterprise_ethernet_order_body_site_access import CreateEnterpriseEthernetOrderBodySiteAccess # noqa: PLC0415
        from ..models.create_enterprise_ethernet_order_body_site_contact import CreateEnterpriseEthernetOrderBodySiteContact # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        quote_id = d.pop("quoteId")

        loc_id = d.pop("locId")

        end_user = d.pop("endUser")

        class_of_service = check_create_enterprise_ethernet_order_body_class_of_service(d.pop("classOfService"))




        bandwidth = check_create_enterprise_ethernet_order_body_bandwidth(d.pop("bandwidth"))




        term = check_create_enterprise_ethernet_order_body_term(d.pop("term"))




        restoration_sla = check_create_enterprise_ethernet_order_body_restoration_sla(d.pop("restorationSla"))




        mounting = check_create_enterprise_ethernet_order_body_mounting(d.pop("mounting"))




        power_supply_1 = check_create_enterprise_ethernet_order_body_power_supply_1(d.pop("powerSupply1"))




        interface_type = check_create_enterprise_ethernet_order_body_interface_type(d.pop("interfaceType"))




        site_contact = CreateEnterpriseEthernetOrderBodySiteContact.from_dict(d.pop("siteContact"))




        def _parse_power_supply_2(data: object) -> CreateEnterpriseEthernetOrderBodyPowerSupply2Type1 | CreateEnterpriseEthernetOrderBodyPowerSupply2Type2Type1 | CreateEnterpriseEthernetOrderBodyPowerSupply2Type3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                power_supply_2_type_1 = check_create_enterprise_ethernet_order_body_power_supply_2_type_1(data)



                return power_supply_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                power_supply_2_type_2_type_1 = check_create_enterprise_ethernet_order_body_power_supply_2_type_2_type_1(data)



                return power_supply_2_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                power_supply_2_type_3_type_1 = check_create_enterprise_ethernet_order_body_power_supply_2_type_3_type_1(data)



                return power_supply_2_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateEnterpriseEthernetOrderBodyPowerSupply2Type1 | CreateEnterpriseEthernetOrderBodyPowerSupply2Type2Type1 | CreateEnterpriseEthernetOrderBodyPowerSupply2Type3Type1 | None | Unset, data)

        power_supply_2 = _parse_power_supply_2(d.pop("powerSupply2", UNSET))


        _site_access = d.pop("siteAccess", UNSET)
        site_access: CreateEnterpriseEthernetOrderBodySiteAccess | Unset
        if isinstance(_site_access,  Unset):
            site_access = UNSET
        else:
            site_access = CreateEnterpriseEthernetOrderBodySiteAccess.from_dict(_site_access)




        def _parse_order_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_reference = _parse_order_reference(d.pop("orderReference", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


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


        create_enterprise_ethernet_order_body = cls(
            quote_id=quote_id,
            loc_id=loc_id,
            end_user=end_user,
            class_of_service=class_of_service,
            bandwidth=bandwidth,
            term=term,
            restoration_sla=restoration_sla,
            mounting=mounting,
            power_supply_1=power_supply_1,
            interface_type=interface_type,
            site_contact=site_contact,
            power_supply_2=power_supply_2,
            site_access=site_access,
            order_reference=order_reference,
            notes=notes,
            external_ref=external_ref,
            metadata=metadata,
        )


        create_enterprise_ethernet_order_body.additional_properties = d
        return create_enterprise_ethernet_order_body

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
