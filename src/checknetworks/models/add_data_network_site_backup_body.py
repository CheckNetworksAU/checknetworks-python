from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="AddDataNetworkSiteBackupBody")



@_attrs_define
class AddDataNetworkSiteBackupBody:
    """ 
        Attributes:
            service_id (str): The backup service, by any reference `/data/services` takes. Example: PRI000000000151.
            check_address (str): The IPv4 address of your device at the site, which answers on
                both services. On a routed network, a host of the site's subnet
                other than our gateway.
                 Example: 192.168.1.1.
     """

    service_id: str
    check_address: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_id = self.service_id

        check_address = self.check_address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "checkAddress": check_address,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_id = d.pop("serviceId")

        check_address = d.pop("checkAddress")

        add_data_network_site_backup_body = cls(
            service_id=service_id,
            check_address=check_address,
        )


        add_data_network_site_backup_body.additional_properties = d
        return add_data_network_site_backup_body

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
