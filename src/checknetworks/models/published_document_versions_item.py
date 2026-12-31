from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.published_document_versions_item_source import check_published_document_versions_item_source
from ..models.published_document_versions_item_source import PublishedDocumentVersionsItemSource
from ..models.published_document_versions_item_state import check_published_document_versions_item_state
from ..models.published_document_versions_item_state import PublishedDocumentVersionsItemState
from typing import cast
import datetime






T = TypeVar("T", bound="PublishedDocumentVersionsItem")



@_attrs_define
class PublishedDocumentVersionsItem:
    """ 
        Attributes:
            version (int):
            source (PublishedDocumentVersionsItemSource):
            published_at (datetime.datetime):
            approved_by_name (str):
            approved_by_title (str):
            state (PublishedDocumentVersionsItemState): `current` is what your end users read now. `superseded` has a
                newer version after it, and `withdrawn` was withdrawn with its
                document; for terms, both stay on the public page as earlier
                versions. `taken_down` was published by mistake and is off the
                page.
            taken_down_at (datetime.datetime | None):
            taken_down_by_name (None | str): The person who took it down in the portal.
            taken_down_reason (None | str): The reason they gave. Your end users never see it.
     """

    version: int
    source: PublishedDocumentVersionsItemSource
    published_at: datetime.datetime
    approved_by_name: str
    approved_by_title: str
    state: PublishedDocumentVersionsItemState
    taken_down_at: datetime.datetime | None
    taken_down_by_name: None | str
    taken_down_reason: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        version = self.version

        source: str = self.source

        published_at = self.published_at.isoformat()

        approved_by_name = self.approved_by_name

        approved_by_title = self.approved_by_title

        state: str = self.state

        taken_down_at: None | str
        if isinstance(self.taken_down_at, datetime.datetime):
            taken_down_at = self.taken_down_at.isoformat()
        else:
            taken_down_at = self.taken_down_at

        taken_down_by_name: None | str
        taken_down_by_name = self.taken_down_by_name

        taken_down_reason: None | str
        taken_down_reason = self.taken_down_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "version": version,
            "source": source,
            "publishedAt": published_at,
            "approvedByName": approved_by_name,
            "approvedByTitle": approved_by_title,
            "state": state,
            "takenDownAt": taken_down_at,
            "takenDownByName": taken_down_by_name,
            "takenDownReason": taken_down_reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        source = check_published_document_versions_item_source(d.pop("source"))




        published_at = datetime.datetime.fromisoformat(d.pop("publishedAt"))




        approved_by_name = d.pop("approvedByName")

        approved_by_title = d.pop("approvedByTitle")

        state = check_published_document_versions_item_state(d.pop("state"))




        def _parse_taken_down_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                taken_down_at_type_0 = datetime.datetime.fromisoformat(data)



                return taken_down_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        taken_down_at = _parse_taken_down_at(d.pop("takenDownAt"))


        def _parse_taken_down_by_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        taken_down_by_name = _parse_taken_down_by_name(d.pop("takenDownByName"))


        def _parse_taken_down_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        taken_down_reason = _parse_taken_down_reason(d.pop("takenDownReason"))


        published_document_versions_item = cls(
            version=version,
            source=source,
            published_at=published_at,
            approved_by_name=approved_by_name,
            approved_by_title=approved_by_title,
            state=state,
            taken_down_at=taken_down_at,
            taken_down_by_name=taken_down_by_name,
            taken_down_reason=taken_down_reason,
        )


        published_document_versions_item.additional_properties = d
        return published_document_versions_item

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
