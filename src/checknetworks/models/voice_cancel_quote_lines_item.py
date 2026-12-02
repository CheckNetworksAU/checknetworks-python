from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.voice_cancel_quote_lines_item_product_type_0 import VoiceCancelQuoteLinesItemProductType0





T = TypeVar("T", bound="VoiceCancelQuoteLinesItem")



@_attrs_define
class VoiceCancelQuoteLinesItem:
    """ 
        Attributes:
            product (None | VoiceCancelQuoteLinesItemProductType0):
            term_ends_on (datetime.date | None):
            chargeable (bool):
            charge_ex_gst (str):
            charge_gst (str):
            charge_inc_gst (str):
            charge_waived (bool):
     """

    product: None | VoiceCancelQuoteLinesItemProductType0
    term_ends_on: datetime.date | None
    chargeable: bool
    charge_ex_gst: str
    charge_gst: str
    charge_inc_gst: str
    charge_waived: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.voice_cancel_quote_lines_item_product_type_0 import VoiceCancelQuoteLinesItemProductType0 # noqa: PLC0415
        product: dict[str, Any] | None
        if isinstance(self.product, VoiceCancelQuoteLinesItemProductType0):
            product = self.product.to_dict()
        else:
            product = self.product

        term_ends_on: None | str
        if isinstance(self.term_ends_on, datetime.date):
            term_ends_on = self.term_ends_on.isoformat()
        else:
            term_ends_on = self.term_ends_on

        chargeable = self.chargeable

        charge_ex_gst = self.charge_ex_gst

        charge_gst = self.charge_gst

        charge_inc_gst = self.charge_inc_gst

        charge_waived = self.charge_waived


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "product": product,
            "termEndsOn": term_ends_on,
            "chargeable": chargeable,
            "chargeExGst": charge_ex_gst,
            "chargeGst": charge_gst,
            "chargeIncGst": charge_inc_gst,
            "chargeWaived": charge_waived,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.voice_cancel_quote_lines_item_product_type_0 import VoiceCancelQuoteLinesItemProductType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_product(data: object) -> None | VoiceCancelQuoteLinesItemProductType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                product_type_0 = VoiceCancelQuoteLinesItemProductType0.from_dict(data)



                return product_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | VoiceCancelQuoteLinesItemProductType0, data)

        product = _parse_product(d.pop("product"))


        def _parse_term_ends_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                term_ends_on_type_0 = datetime.date.fromisoformat(data)



                return term_ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        term_ends_on = _parse_term_ends_on(d.pop("termEndsOn"))


        chargeable = d.pop("chargeable")

        charge_ex_gst = d.pop("chargeExGst")

        charge_gst = d.pop("chargeGst")

        charge_inc_gst = d.pop("chargeIncGst")

        charge_waived = d.pop("chargeWaived")

        voice_cancel_quote_lines_item = cls(
            product=product,
            term_ends_on=term_ends_on,
            chargeable=chargeable,
            charge_ex_gst=charge_ex_gst,
            charge_gst=charge_gst,
            charge_inc_gst=charge_inc_gst,
            charge_waived=charge_waived,
        )


        voice_cancel_quote_lines_item.additional_properties = d
        return voice_cancel_quote_lines_item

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
