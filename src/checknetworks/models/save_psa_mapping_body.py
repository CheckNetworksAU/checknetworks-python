from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.save_psa_mapping_body_charges import SavePsaMappingBodyCharges
  from ..models.save_psa_mapping_body_products import SavePsaMappingBodyProducts





T = TypeVar("T", bound="SavePsaMappingBody")



@_attrs_define
class SavePsaMappingBody:
    """ 
        Attributes:
            default (None | str | Unset):  Example: I-MISC.
            products (SavePsaMappingBodyProducts | Unset): An item by product ID.
            charges (SavePsaMappingBodyCharges | Unset): An item by your own charge's ID.
     """

    default: None | str | Unset = UNSET
    products: SavePsaMappingBodyProducts | Unset = UNSET
    charges: SavePsaMappingBodyCharges | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.save_psa_mapping_body_charges import SavePsaMappingBodyCharges # noqa: PLC0415
        from ..models.save_psa_mapping_body_products import SavePsaMappingBodyProducts # noqa: PLC0415
        default: None | str | Unset
        if isinstance(self.default, Unset):
            default = UNSET
        else:
            default = self.default

        products: dict[str, Any] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = self.products.to_dict()

        charges: dict[str, Any] | Unset = UNSET
        if not isinstance(self.charges, Unset):
            charges = self.charges.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if default is not UNSET:
            field_dict["default"] = default
        if products is not UNSET:
            field_dict["products"] = products
        if charges is not UNSET:
            field_dict["charges"] = charges

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.save_psa_mapping_body_charges import SavePsaMappingBodyCharges # noqa: PLC0415
        from ..models.save_psa_mapping_body_products import SavePsaMappingBodyProducts # noqa: PLC0415
        d = dict(src_dict)
        def _parse_default(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default = _parse_default(d.pop("default", UNSET))


        _products = d.pop("products", UNSET)
        products: SavePsaMappingBodyProducts | Unset
        if isinstance(_products,  Unset):
            products = UNSET
        else:
            products = SavePsaMappingBodyProducts.from_dict(_products)




        _charges = d.pop("charges", UNSET)
        charges: SavePsaMappingBodyCharges | Unset
        if isinstance(_charges,  Unset):
            charges = UNSET
        else:
            charges = SavePsaMappingBodyCharges.from_dict(_charges)




        save_psa_mapping_body = cls(
            default=default,
            products=products,
            charges=charges,
        )


        save_psa_mapping_body.additional_properties = d
        return save_psa_mapping_body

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
