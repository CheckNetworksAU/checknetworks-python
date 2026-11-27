from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.provisioning_layer_2_link_destination import ProvisioningLayer2LinkDestination
  from ..models.provisioning_layer_2_link_source import ProvisioningLayer2LinkSource





T = TypeVar("T", bound="ProvisioningLayer2Link")



@_attrs_define
class ProvisioningLayer2Link:
    """ 
        Attributes:
            source (ProvisioningLayer2LinkSource | Unset):
            destination (ProvisioningLayer2LinkDestination | Unset):
     """

    source: ProvisioningLayer2LinkSource | Unset = UNSET
    destination: ProvisioningLayer2LinkDestination | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.provisioning_layer_2_link_destination import ProvisioningLayer2LinkDestination # noqa: PLC0415
        from ..models.provisioning_layer_2_link_source import ProvisioningLayer2LinkSource # noqa: PLC0415
        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        destination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.destination, Unset):
            destination = self.destination.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if source is not UNSET:
            field_dict["source"] = source
        if destination is not UNSET:
            field_dict["destination"] = destination

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provisioning_layer_2_link_destination import ProvisioningLayer2LinkDestination # noqa: PLC0415
        from ..models.provisioning_layer_2_link_source import ProvisioningLayer2LinkSource # noqa: PLC0415
        d = dict(src_dict)
        _source = d.pop("source", UNSET)
        source: ProvisioningLayer2LinkSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = ProvisioningLayer2LinkSource.from_dict(_source)




        _destination = d.pop("destination", UNSET)
        destination: ProvisioningLayer2LinkDestination | Unset
        if isinstance(_destination,  Unset):
            destination = UNSET
        else:
            destination = ProvisioningLayer2LinkDestination.from_dict(_destination)




        provisioning_layer_2_link = cls(
            source=source,
            destination=destination,
        )


        provisioning_layer_2_link.additional_properties = d
        return provisioning_layer_2_link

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
