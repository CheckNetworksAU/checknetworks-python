from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.put_retail_document_body_sections_item import PutRetailDocumentBodySectionsItem





T = TypeVar("T", bound="PutRetailDocumentBody")



@_attrs_define
class PutRetailDocumentBody:
    """ 
        Attributes:
            document_id (str | Unset): One of your documents, by its `id`. Only for a kind that takes several.
            name (str | Unset): The document's name. Only for a kind that takes several.
            sections (list[PutRetailDocumentBodySectionsItem] | Unset):
            summary (None | str | Unset): Only for a kind that takes a summary, such as
                `payment-assistance`, whose summary can be up to 500 words.
                Sent alone, it leaves your PDF or link in place, as the page
                shows it beside either. Empty goes back to our text.
            url (str | Unset): A full http or https address. Not with `sections` or `summary`.
            affiliated (bool | Unset): Whether you are affiliated with a network the document names. The sentence that says
                so changes with it.
     """

    document_id: str | Unset = UNSET
    name: str | Unset = UNSET
    sections: list[PutRetailDocumentBodySectionsItem] | Unset = UNSET
    summary: None | str | Unset = UNSET
    url: str | Unset = UNSET
    affiliated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.put_retail_document_body_sections_item import PutRetailDocumentBodySectionsItem # noqa: PLC0415
        document_id = self.document_id

        name = self.name

        sections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sections, Unset):
            sections = []
            for sections_item_data in self.sections:
                sections_item = sections_item_data.to_dict()
                sections.append(sections_item)



        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        url = self.url

        affiliated = self.affiliated


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if document_id is not UNSET:
            field_dict["documentId"] = document_id
        if name is not UNSET:
            field_dict["name"] = name
        if sections is not UNSET:
            field_dict["sections"] = sections
        if summary is not UNSET:
            field_dict["summary"] = summary
        if url is not UNSET:
            field_dict["url"] = url
        if affiliated is not UNSET:
            field_dict["affiliated"] = affiliated

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.put_retail_document_body_sections_item import PutRetailDocumentBodySectionsItem # noqa: PLC0415
        d = dict(src_dict)
        document_id = d.pop("documentId", UNSET)

        name = d.pop("name", UNSET)

        _sections = d.pop("sections", UNSET)
        sections: list[PutRetailDocumentBodySectionsItem] | Unset = UNSET
        if _sections is not UNSET:
            sections = []
            for sections_item_data in _sections:
                sections_item = PutRetailDocumentBodySectionsItem.from_dict(sections_item_data)



                sections.append(sections_item)


        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))


        url = d.pop("url", UNSET)

        affiliated = d.pop("affiliated", UNSET)

        put_retail_document_body = cls(
            document_id=document_id,
            name=name,
            sections=sections,
            summary=summary,
            url=url,
            affiliated=affiliated,
        )


        put_retail_document_body.additional_properties = d
        return put_retail_document_body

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
