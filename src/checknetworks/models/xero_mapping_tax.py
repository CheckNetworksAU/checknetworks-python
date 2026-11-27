from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="XeroMappingTax")



@_attrs_define
class XeroMappingTax:
    """ The Xero tax rate for GST lines (`taxed`), GST-free lines (`free`) and lines with no GST (`none`).

        Attributes:
            taxed (None | str | Unset):  Example: OUTPUT.
            free (None | str | Unset):  Example: EXEMPTOUTPUT.
            none (None | str | Unset):  Example: BASEXCLUDED.
     """

    taxed: None | str | Unset = UNSET
    free: None | str | Unset = UNSET
    none: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        taxed: None | str | Unset
        if isinstance(self.taxed, Unset):
            taxed = UNSET
        else:
            taxed = self.taxed

        free: None | str | Unset
        if isinstance(self.free, Unset):
            free = UNSET
        else:
            free = self.free

        none: None | str | Unset
        if isinstance(self.none, Unset):
            none = UNSET
        else:
            none = self.none


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if taxed is not UNSET:
            field_dict["taxed"] = taxed
        if free is not UNSET:
            field_dict["free"] = free
        if none is not UNSET:
            field_dict["none"] = none

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_taxed(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        taxed = _parse_taxed(d.pop("taxed", UNSET))


        def _parse_free(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        free = _parse_free(d.pop("free", UNSET))


        def _parse_none(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        none = _parse_none(d.pop("none", UNSET))


        xero_mapping_tax = cls(
            taxed=taxed,
            free=free,
            none=none,
        )


        xero_mapping_tax.additional_properties = d
        return xero_mapping_tax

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
