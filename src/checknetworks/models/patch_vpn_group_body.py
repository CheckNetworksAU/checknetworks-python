from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.patch_vpn_group_body_access_mode import check_patch_vpn_group_body_access_mode
from ..models.patch_vpn_group_body_access_mode import PatchVpnGroupBodyAccessMode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PatchVpnGroupBody")



@_attrs_define
class PatchVpnGroupBody:
    """ 
        Attributes:
            name (str | Unset):
            access_mode (PatchVpnGroupBodyAccessMode | Unset):
            destinations (list[str] | Unset):
            notes (None | str | Unset):
     """

    name: str | Unset = UNSET
    access_mode: PatchVpnGroupBodyAccessMode | Unset = UNSET
    destinations: list[str] | Unset = UNSET
    notes: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        access_mode: str | Unset = UNSET
        if not isinstance(self.access_mode, Unset):
            access_mode = self.access_mode


        destinations: list[str] | Unset = UNSET
        if not isinstance(self.destinations, Unset):
            destinations = self.destinations



        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if access_mode is not UNSET:
            field_dict["accessMode"] = access_mode
        if destinations is not UNSET:
            field_dict["destinations"] = destinations
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _access_mode = d.pop("accessMode", UNSET)
        access_mode: PatchVpnGroupBodyAccessMode | Unset
        if isinstance(_access_mode,  Unset):
            access_mode = UNSET
        else:
            access_mode = check_patch_vpn_group_body_access_mode(_access_mode)




        destinations = cast(list[str], d.pop("destinations", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        patch_vpn_group_body = cls(
            name=name,
            access_mode=access_mode,
            destinations=destinations,
            notes=notes,
        )


        patch_vpn_group_body.additional_properties = d
        return patch_vpn_group_body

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
