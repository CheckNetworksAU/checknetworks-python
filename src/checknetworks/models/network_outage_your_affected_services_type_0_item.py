from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.network_outage_your_affected_services_type_0_item_category import check_network_outage_your_affected_services_type_0_item_category
from ..models.network_outage_your_affected_services_type_0_item_category import NetworkOutageYourAffectedServicesType0ItemCategory
from typing import cast






T = TypeVar("T", bound="NetworkOutageYourAffectedServicesType0Item")



@_attrs_define
class NetworkOutageYourAffectedServicesType0Item:
    """ 
        Attributes:
            service (str): The service's reference (a data service id, trunk or number), a Hosted PBX's name, or `Portals
                and API` for an outage on our portals and API, which reaches your account as a whole. Example: PRI000012345678.
            category (NetworkOutageYourAffectedServicesType0ItemCategory): The kind of service.
            address (None | str): The service address. Null when it is masked (`addressMasked`), or when we hold none.
                Example: 12 Sturt Street, Ballarat VIC 3350.
            address_masked (bool): True when we withhold the address because the end user has a family violence safety
                record. The End Users list in the portal withholds their contact details the same way.
            end_user (None | str): The end user the service belongs to, by its public number. Null for a service you hold
                yourself. Example: 100042.
     """

    service: str
    category: NetworkOutageYourAffectedServicesType0ItemCategory
    address: None | str
    address_masked: bool
    end_user: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service = self.service

        category: str = self.category

        address: None | str
        address = self.address

        address_masked = self.address_masked

        end_user: None | str
        end_user = self.end_user


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "service": service,
            "category": category,
            "address": address,
            "addressMasked": address_masked,
            "endUser": end_user,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service = d.pop("service")

        category = check_network_outage_your_affected_services_type_0_item_category(d.pop("category"))




        def _parse_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        address = _parse_address(d.pop("address"))


        address_masked = d.pop("addressMasked")

        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        network_outage_your_affected_services_type_0_item = cls(
            service=service,
            category=category,
            address=address,
            address_masked=address_masked,
            end_user=end_user,
        )


        network_outage_your_affected_services_type_0_item.additional_properties = d
        return network_outage_your_affected_services_type_0_item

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
