from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ListColocationSitesResponse200ResultsItem")



@_attrs_define
class ListColocationSitesResponse200ResultsItem:
    """ 
        Attributes:
            id (str): The site's code. Example: SYD1.
            name (str):  Example: Equinix SY1.
            label (str): The site as the portal names it. Example: SYD1 — Equinix SY1.
            default_power_amps (int | None): The power a new service at this site includes, in amps, when the tier does not
                say.
     """

    id: str
    name: str
    label: str
    default_power_amps: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        label = self.label

        default_power_amps: int | None
        default_power_amps = self.default_power_amps


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "label": label,
            "defaultPowerAmps": default_power_amps,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        label = d.pop("label")

        def _parse_default_power_amps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        default_power_amps = _parse_default_power_amps(d.pop("defaultPowerAmps"))


        list_colocation_sites_response_200_results_item = cls(
            id=id,
            name=name,
            label=label,
            default_power_amps=default_power_amps,
        )


        list_colocation_sites_response_200_results_item.additional_properties = d
        return list_colocation_sites_response_200_results_item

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
