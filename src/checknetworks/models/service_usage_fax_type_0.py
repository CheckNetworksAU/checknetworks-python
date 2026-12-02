from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ServiceUsageFaxType0")



@_attrs_define
class ServiceUsageFaxType0:
    """ The pages sent on this fax plan. Its monthly charges are not usage and are not here. Null for a service that carries
    no fax.

        Attributes:
            documents (int): Faxes sent.
            pages (int):
            pages_charged (int):
            pages_included (int): Pages a Fax Bundle includes, at $0.
            charge_ex_gst (str): The charged pages, priced together for the period at the price for that many pages, as the
                invoice prices them. Example: 3.60.
     """

    documents: int
    pages: int
    pages_charged: int
    pages_included: int
    charge_ex_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        documents = self.documents

        pages = self.pages

        pages_charged = self.pages_charged

        pages_included = self.pages_included

        charge_ex_gst = self.charge_ex_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "documents": documents,
            "pages": pages,
            "pagesCharged": pages_charged,
            "pagesIncluded": pages_included,
            "chargeExGst": charge_ex_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        documents = d.pop("documents")

        pages = d.pop("pages")

        pages_charged = d.pop("pagesCharged")

        pages_included = d.pop("pagesIncluded")

        charge_ex_gst = d.pop("chargeExGst")

        service_usage_fax_type_0 = cls(
            documents=documents,
            pages=pages,
            pages_charged=pages_charged,
            pages_included=pages_included,
            charge_ex_gst=charge_ex_gst,
        )


        service_usage_fax_type_0.additional_properties = d
        return service_usage_fax_type_0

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
