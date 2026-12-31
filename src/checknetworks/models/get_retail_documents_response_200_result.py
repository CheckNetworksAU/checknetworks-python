from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.get_retail_documents_response_200_result_documents_item import GetRetailDocumentsResponse200ResultDocumentsItem





T = TypeVar("T", bound="GetRetailDocumentsResponse200Result")



@_attrs_define
class GetRetailDocumentsResponse200Result:
    """ 
        Attributes:
            documents (list[GetRetailDocumentsResponse200ResultDocumentsItem]):
            portal_url (str): The portal page where a named person approves and publishes them.
     """

    documents: list[GetRetailDocumentsResponse200ResultDocumentsItem]
    portal_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_retail_documents_response_200_result_documents_item import GetRetailDocumentsResponse200ResultDocumentsItem # noqa: PLC0415
        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)



        portal_url = self.portal_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "documents": documents,
            "portalUrl": portal_url,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_retail_documents_response_200_result_documents_item import GetRetailDocumentsResponse200ResultDocumentsItem # noqa: PLC0415
        d = dict(src_dict)
        documents = []
        _documents = d.pop("documents")
        for documents_item_data in (_documents):
            documents_item = GetRetailDocumentsResponse200ResultDocumentsItem.from_dict(documents_item_data)



            documents.append(documents_item)


        portal_url = d.pop("portalUrl")

        get_retail_documents_response_200_result = cls(
            documents=documents,
            portal_url=portal_url,
        )


        get_retail_documents_response_200_result.additional_properties = d
        return get_retail_documents_response_200_result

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
