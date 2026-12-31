from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.published_document_live_type_0_source import check_published_document_live_type_0_source
from ..models.published_document_live_type_0_source import PublishedDocumentLiveType0Source
from typing import cast
import datetime






T = TypeVar("T", bound="PublishedDocumentLiveType0")



@_attrs_define
class PublishedDocumentLiveType0:
    """ The version your end users read now, or null.

        Attributes:
            version (int):
            source (PublishedDocumentLiveType0Source):
            published_at (datetime.datetime):
            approved_by_name (str):
            approved_by_title (str):
     """

    version: int
    source: PublishedDocumentLiveType0Source
    published_at: datetime.datetime
    approved_by_name: str
    approved_by_title: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        version = self.version

        source: str = self.source

        published_at = self.published_at.isoformat()

        approved_by_name = self.approved_by_name

        approved_by_title = self.approved_by_title


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "version": version,
            "source": source,
            "publishedAt": published_at,
            "approvedByName": approved_by_name,
            "approvedByTitle": approved_by_title,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        source = check_published_document_live_type_0_source(d.pop("source"))




        published_at = datetime.datetime.fromisoformat(d.pop("publishedAt"))




        approved_by_name = d.pop("approvedByName")

        approved_by_title = d.pop("approvedByTitle")

        published_document_live_type_0 = cls(
            version=version,
            source=source,
            published_at=published_at,
            approved_by_name=approved_by_name,
            approved_by_title=approved_by_title,
        )


        published_document_live_type_0.additional_properties = d
        return published_document_live_type_0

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
