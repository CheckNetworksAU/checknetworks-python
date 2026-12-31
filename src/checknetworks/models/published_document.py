from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.published_document_source import check_published_document_source
from ..models.published_document_source import PublishedDocumentSource
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.published_document_live_type_0 import PublishedDocumentLiveType0
  from ..models.published_document_sections_item import PublishedDocumentSectionsItem
  from ..models.published_document_versions_item import PublishedDocumentVersionsItem





T = TypeVar("T", bound="PublishedDocument")



@_attrs_define
class PublishedDocument:
    """ One document: its draft, and the version your end users read now. Changing
    the draft changes nothing they read until it is published again.

        Attributes:
            id (None | str): Null until you first save it.
            name (None | str): Only for a kind that takes several documents.
            source (PublishedDocumentSource): What the draft is. `template` is the text in `sections`, `upload` your own
                PDF, `link` a page on your website.
            sections (list[PublishedDocumentSectionsItem]): The draft's text. Until you change it, our text.
            summary (None | str): Only for a kind that takes a summary, which is ours until you write your own. It shows
                beside a PDF or a link too.
            file_name (None | str): The name of the PDF you uploaded.
            url (None | str):
            affiliated (bool): You are affiliated with a network the document names. Only for a kind that says so.
            outstanding (list[str]): What stops the draft being published. Empty when it is ready.
            unpublished_changes (bool): The draft differs from the version your end users read now.
            review_due_on (datetime.date | None):
            live (None | PublishedDocumentLiveType0): The version your end users read now, or null.
            versions (list[PublishedDocumentVersionsItem]): Every version you have published, newest first.
     """

    id: None | str
    name: None | str
    source: PublishedDocumentSource
    sections: list[PublishedDocumentSectionsItem]
    summary: None | str
    file_name: None | str
    url: None | str
    affiliated: bool
    outstanding: list[str]
    unpublished_changes: bool
    review_due_on: datetime.date | None
    live: None | PublishedDocumentLiveType0
    versions: list[PublishedDocumentVersionsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.published_document_live_type_0 import PublishedDocumentLiveType0 # noqa: PLC0415
        from ..models.published_document_sections_item import PublishedDocumentSectionsItem # noqa: PLC0415
        from ..models.published_document_versions_item import PublishedDocumentVersionsItem # noqa: PLC0415
        id: None | str
        id = self.id

        name: None | str
        name = self.name

        source: str = self.source

        sections = []
        for sections_item_data in self.sections:
            sections_item = sections_item_data.to_dict()
            sections.append(sections_item)



        summary: None | str
        summary = self.summary

        file_name: None | str
        file_name = self.file_name

        url: None | str
        url = self.url

        affiliated = self.affiliated

        outstanding = self.outstanding



        unpublished_changes = self.unpublished_changes

        review_due_on: None | str
        if isinstance(self.review_due_on, datetime.date):
            review_due_on = self.review_due_on.isoformat()
        else:
            review_due_on = self.review_due_on

        live: dict[str, Any] | None
        if isinstance(self.live, PublishedDocumentLiveType0):
            live = self.live.to_dict()
        else:
            live = self.live

        versions = []
        for versions_item_data in self.versions:
            versions_item = versions_item_data.to_dict()
            versions.append(versions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "source": source,
            "sections": sections,
            "summary": summary,
            "fileName": file_name,
            "url": url,
            "affiliated": affiliated,
            "outstanding": outstanding,
            "unpublishedChanges": unpublished_changes,
            "reviewDueOn": review_due_on,
            "live": live,
            "versions": versions,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_document_live_type_0 import PublishedDocumentLiveType0 # noqa: PLC0415
        from ..models.published_document_sections_item import PublishedDocumentSectionsItem # noqa: PLC0415
        from ..models.published_document_versions_item import PublishedDocumentVersionsItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        source = check_published_document_source(d.pop("source"))




        sections = []
        _sections = d.pop("sections")
        for sections_item_data in (_sections):
            sections_item = PublishedDocumentSectionsItem.from_dict(sections_item_data)



            sections.append(sections_item)


        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))


        def _parse_file_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        file_name = _parse_file_name(d.pop("fileName"))


        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))


        affiliated = d.pop("affiliated")

        outstanding = cast(list[str], d.pop("outstanding"))


        unpublished_changes = d.pop("unpublishedChanges")

        def _parse_review_due_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                review_due_on_type_0 = datetime.date.fromisoformat(data)



                return review_due_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        review_due_on = _parse_review_due_on(d.pop("reviewDueOn"))


        def _parse_live(data: object) -> None | PublishedDocumentLiveType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                live_type_0 = PublishedDocumentLiveType0.from_dict(data)



                return live_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PublishedDocumentLiveType0, data)

        live = _parse_live(d.pop("live"))


        versions = []
        _versions = d.pop("versions")
        for versions_item_data in (_versions):
            versions_item = PublishedDocumentVersionsItem.from_dict(versions_item_data)



            versions.append(versions_item)


        published_document = cls(
            id=id,
            name=name,
            source=source,
            sections=sections,
            summary=summary,
            file_name=file_name,
            url=url,
            affiliated=affiliated,
            outstanding=outstanding,
            unpublished_changes=unpublished_changes,
            review_due_on=review_due_on,
            live=live,
            versions=versions,
        )


        published_document.additional_properties = d
        return published_document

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
