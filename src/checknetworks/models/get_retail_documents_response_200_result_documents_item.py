from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_retail_documents_response_200_result_documents_item_state import check_get_retail_documents_response_200_result_documents_item_state
from ..models.get_retail_documents_response_200_result_documents_item_state import GetRetailDocumentsResponse200ResultDocumentsItemState
from ..models.published_document_kind import check_published_document_kind
from ..models.published_document_kind import PublishedDocumentKind
from typing import cast
import datetime






T = TypeVar("T", bound="GetRetailDocumentsResponse200ResultDocumentsItem")



@_attrs_define
class GetRetailDocumentsResponse200ResultDocumentsItem:
    """ 
        Attributes:
            kind (PublishedDocumentKind): A kind of document you publish to your end users. It is also the page's
                address on your portal's domain: `/info/support`.
            title (str):  Example: Support and Fees.
            state (GetRetailDocumentsResponse200ResultDocumentsItemState): `outstanding` is not published. `review_due` is
                published, and either its review date has come or `note` says what it no longer covers.
            published_at (datetime.datetime | None):
            review_due_on (datetime.date | None):
            note (None | str): What the published text no longer covers.
     """

    kind: PublishedDocumentKind
    title: str
    state: GetRetailDocumentsResponse200ResultDocumentsItemState
    published_at: datetime.datetime | None
    review_due_on: datetime.date | None
    note: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        title = self.title

        state: str = self.state

        published_at: None | str
        if isinstance(self.published_at, datetime.datetime):
            published_at = self.published_at.isoformat()
        else:
            published_at = self.published_at

        review_due_on: None | str
        if isinstance(self.review_due_on, datetime.date):
            review_due_on = self.review_due_on.isoformat()
        else:
            review_due_on = self.review_due_on

        note: None | str
        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "title": title,
            "state": state,
            "publishedAt": published_at,
            "reviewDueOn": review_due_on,
            "note": note,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_published_document_kind(d.pop("kind"))




        title = d.pop("title")

        state = check_get_retail_documents_response_200_result_documents_item_state(d.pop("state"))




        def _parse_published_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                published_at_type_0 = datetime.datetime.fromisoformat(data)



                return published_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        published_at = _parse_published_at(d.pop("publishedAt"))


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


        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))


        get_retail_documents_response_200_result_documents_item = cls(
            kind=kind,
            title=title,
            state=state,
            published_at=published_at,
            review_due_on=review_due_on,
            note=note,
        )


        get_retail_documents_response_200_result_documents_item.additional_properties = d
        return get_retail_documents_response_200_result_documents_item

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
