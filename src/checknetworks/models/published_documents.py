from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.published_document_kind import check_published_document_kind
from ..models.published_document_kind import PublishedDocumentKind
from typing import cast

if TYPE_CHECKING:
  from ..models.published_document import PublishedDocument





T = TypeVar("T", bound="PublishedDocuments")



@_attrs_define
class PublishedDocuments:
    """ Your documents of one kind. Most kinds hold one. A kind with `takesNames`
    holds several, each with a name.

        Attributes:
            kind (PublishedDocumentKind): A kind of document you publish to your end users. It is also the page's
                address on your portal's domain: `/info/support`.
            title (str):  Example: Support and Fees.
            clause (str): The rule it is published for.
            takes_names (bool):
            documents (list[PublishedDocument]):
            portal_url (str): The portal page where a named person approves and publishes them.
     """

    kind: PublishedDocumentKind
    title: str
    clause: str
    takes_names: bool
    documents: list[PublishedDocument]
    portal_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.published_document import PublishedDocument # noqa: PLC0415
        kind: str = self.kind

        title = self.title

        clause = self.clause

        takes_names = self.takes_names

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)



        portal_url = self.portal_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "title": title,
            "clause": clause,
            "takesNames": takes_names,
            "documents": documents,
            "portalUrl": portal_url,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_document import PublishedDocument # noqa: PLC0415
        d = dict(src_dict)
        kind = check_published_document_kind(d.pop("kind"))




        title = d.pop("title")

        clause = d.pop("clause")

        takes_names = d.pop("takesNames")

        documents = []
        _documents = d.pop("documents")
        for documents_item_data in (_documents):
            documents_item = PublishedDocument.from_dict(documents_item_data)



            documents.append(documents_item)


        portal_url = d.pop("portalUrl")

        published_documents = cls(
            kind=kind,
            title=title,
            clause=clause,
            takes_names=takes_names,
            documents=documents,
            portal_url=portal_url,
        )


        published_documents.additional_properties = d
        return published_documents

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
