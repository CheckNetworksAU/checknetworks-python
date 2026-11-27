from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.provisioning_layer_2_link import ProvisioningLayer2Link
  from ..models.provisioning_layer_2_tagging import ProvisioningLayer2Tagging





T = TypeVar("T", bound="ProvisioningLayer2Details")



@_attrs_define
class ProvisioningLayer2Details:
    """ 
        Attributes:
            link (ProvisioningLayer2Link | Unset):
            tags (ProvisioningLayer2Tagging | Unset):
     """

    link: ProvisioningLayer2Link | Unset = UNSET
    tags: ProvisioningLayer2Tagging | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.provisioning_layer_2_link import ProvisioningLayer2Link # noqa: PLC0415
        from ..models.provisioning_layer_2_tagging import ProvisioningLayer2Tagging # noqa: PLC0415
        link: dict[str, Any] | Unset = UNSET
        if not isinstance(self.link, Unset):
            link = self.link.to_dict()

        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if link is not UNSET:
            field_dict["link"] = link
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provisioning_layer_2_link import ProvisioningLayer2Link # noqa: PLC0415
        from ..models.provisioning_layer_2_tagging import ProvisioningLayer2Tagging # noqa: PLC0415
        d = dict(src_dict)
        _link = d.pop("link", UNSET)
        link: ProvisioningLayer2Link | Unset
        if isinstance(_link,  Unset):
            link = UNSET
        else:
            link = ProvisioningLayer2Link.from_dict(_link)




        _tags = d.pop("tags", UNSET)
        tags: ProvisioningLayer2Tagging | Unset
        if isinstance(_tags,  Unset):
            tags = UNSET
        else:
            tags = ProvisioningLayer2Tagging.from_dict(_tags)




        provisioning_layer_2_details = cls(
            link=link,
            tags=tags,
        )


        provisioning_layer_2_details.additional_properties = d
        return provisioning_layer_2_details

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
