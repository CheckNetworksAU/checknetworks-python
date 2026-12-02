from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ListTransitAsnContactsResponse200ResultsItem")



@_attrs_define
class ListTransitAsnContactsResponse200ResultsItem:
    """ 
        Attributes:
            id (str): The contact's id, as `POST /transit/asn-proofs` takes it in `contactId`.
            masked (str): The contact's email address, masked. Example: n***@ex***.net.
            sources (list[str]): The records that list it, the registry's or PeeringDB's.
     """

    id: str
    masked: str
    sources: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        masked = self.masked

        sources = self.sources




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "masked": masked,
            "sources": sources,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        masked = d.pop("masked")

        sources = cast(list[str], d.pop("sources"))


        list_transit_asn_contacts_response_200_results_item = cls(
            id=id,
            masked=masked,
            sources=sources,
        )


        list_transit_asn_contacts_response_200_results_item.additional_properties = d
        return list_transit_asn_contacts_response_200_results_item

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
