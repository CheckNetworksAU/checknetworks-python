from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.object_to_port_out_body_code import check_object_to_port_out_body_code
from ..models.object_to_port_out_body_code import ObjectToPortOutBodyCode
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ObjectToPortOutBody")



@_attrs_define
class ObjectToPortOutBody:
    """ 
        Attributes:
            code (ObjectToPortOutBodyCode): The grounds for the objection, as the industry response code. Example: 003.
            note (None | str | Unset): Why, in your words. It stays with us. Example: The customer cancelled the service
                last week..
     """

    code: ObjectToPortOutBodyCode
    note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code: str = self.code

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
        })
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = check_object_to_port_out_body_code(d.pop("code"))




        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        object_to_port_out_body = cls(
            code=code,
            note=note,
        )


        object_to_port_out_body.additional_properties = d
        return object_to_port_out_body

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
