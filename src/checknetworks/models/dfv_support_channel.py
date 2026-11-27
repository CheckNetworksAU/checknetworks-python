from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.dfv_support_channel_type import check_dfv_support_channel_type
from ..models.dfv_support_channel_type import DfvSupportChannelType
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="DfvSupportChannel")



@_attrs_define
class DfvSupportChannel:
    """ A way for an affected person to reach you (s18). The statement needs at
    least two different types. At least one must reach a person.

        Attributes:
            id (UUID): The channel's public id.
            type_ (DfvSupportChannelType):
            label (str):
            value (str): The number, address or link.
            connects_to_individual (bool): Reaches a person. Always false for a web form.
            supports_callback (bool):
            hours (None | str):
     """

    id: UUID
    type_: DfvSupportChannelType
    label: str
    value: str
    connects_to_individual: bool
    supports_callback: bool
    hours: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        type_: str = self.type_

        label = self.label

        value = self.value

        connects_to_individual = self.connects_to_individual

        supports_callback = self.supports_callback

        hours: None | str
        hours = self.hours


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "label": label,
            "value": value,
            "connectsToIndividual": connects_to_individual,
            "supportsCallback": supports_callback,
            "hours": hours,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        type_ = check_dfv_support_channel_type(d.pop("type"))




        label = d.pop("label")

        value = d.pop("value")

        connects_to_individual = d.pop("connectsToIndividual")

        supports_callback = d.pop("supportsCallback")

        def _parse_hours(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        hours = _parse_hours(d.pop("hours"))


        dfv_support_channel = cls(
            id=id,
            type_=type_,
            label=label,
            value=value,
            connects_to_individual=connects_to_individual,
            supports_callback=supports_callback,
            hours=hours,
        )


        dfv_support_channel.additional_properties = d
        return dfv_support_channel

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
