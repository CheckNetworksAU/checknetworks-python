from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_number_origination_request_body_type import check_create_number_origination_request_body_type
from ..models.create_number_origination_request_body_type import CreateNumberOriginationRequestBodyType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateNumberOriginationRequestBody")



@_attrs_define
class CreateNumberOriginationRequestBody:
    """ 
        Attributes:
            type_ (CreateNumberOriginationRequestBodyType): What you are asking for.
            note (None | str | Unset): Why. For a block, who is presenting the number, or why it never calls out.
            requester_name (None | str | Unset): The person asking. Required for the two Do Not Carry types, and ignored for
                the others.
            authority (None | str | Unset): What authority they have to ask this for the number. Required for the two Do Not
                Carry types, and ignored for the others.
     """

    type_: CreateNumberOriginationRequestBodyType
    note: None | str | Unset = UNSET
    requester_name: None | str | Unset = UNSET
    authority: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        requester_name: None | str | Unset
        if isinstance(self.requester_name, Unset):
            requester_name = UNSET
        else:
            requester_name = self.requester_name

        authority: None | str | Unset
        if isinstance(self.authority, Unset):
            authority = UNSET
        else:
            authority = self.authority


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
        })
        if note is not UNSET:
            field_dict["note"] = note
        if requester_name is not UNSET:
            field_dict["requesterName"] = requester_name
        if authority is not UNSET:
            field_dict["authority"] = authority

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_create_number_origination_request_body_type(d.pop("type"))




        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_requester_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requester_name = _parse_requester_name(d.pop("requesterName", UNSET))


        def _parse_authority(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        authority = _parse_authority(d.pop("authority", UNSET))


        create_number_origination_request_body = cls(
            type_=type_,
            note=note,
            requester_name=requester_name,
            authority=authority,
        )


        create_number_origination_request_body.additional_properties = d
        return create_number_origination_request_body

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
