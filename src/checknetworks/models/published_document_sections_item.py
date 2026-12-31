from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="PublishedDocumentSectionsItem")



@_attrs_define
class PublishedDocumentSectionsItem:
    """ 
        Attributes:
            key (str):  Example: contact.
            heading (str):
            body (str): Plain text. A blank line starts a paragraph, `- ` a bullet and `1. ` a numbered step.
            guidance (None | str): Our advice on the section. Never published.
            required (bool): You can reword the section but not remove it.
     """

    key: str
    heading: str
    body: str
    guidance: None | str
    required: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        key = self.key

        heading = self.heading

        body = self.body

        guidance: None | str
        guidance = self.guidance

        required = self.required


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "heading": heading,
            "body": body,
            "guidance": guidance,
            "required": required,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        heading = d.pop("heading")

        body = d.pop("body")

        def _parse_guidance(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        guidance = _parse_guidance(d.pop("guidance"))


        required = d.pop("required")

        published_document_sections_item = cls(
            key=key,
            heading=heading,
            body=body,
            guidance=guidance,
            required=required,
        )


        published_document_sections_item.additional_properties = d
        return published_document_sections_item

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
