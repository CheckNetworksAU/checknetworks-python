from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_plan_change_preview_lines_item_kind import check_voice_plan_change_preview_lines_item_kind
from ..models.voice_plan_change_preview_lines_item_kind import VoicePlanChangePreviewLinesItemKind
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.voice_plan_change_preview_lines_item_product import VoicePlanChangePreviewLinesItemProduct





T = TypeVar("T", bound="VoicePlanChangePreviewLinesItem")



@_attrs_define
class VoicePlanChangePreviewLinesItem:
    """ 
        Attributes:
            kind (VoicePlanChangePreviewLinesItemKind):
            product (VoicePlanChangePreviewLinesItemProduct):
            quantity (int):
            from_ (datetime.date):
            to (datetime.date):
            amount_ex_gst (str): Negative for a credit.
            amount_gst (str):
            amount_inc_gst (str):
     """

    kind: VoicePlanChangePreviewLinesItemKind
    product: VoicePlanChangePreviewLinesItemProduct
    quantity: int
    from_: datetime.date
    to: datetime.date
    amount_ex_gst: str
    amount_gst: str
    amount_inc_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.voice_plan_change_preview_lines_item_product import VoicePlanChangePreviewLinesItemProduct # noqa: PLC0415
        kind: str = self.kind

        product = self.product.to_dict()

        quantity = self.quantity

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        amount_ex_gst = self.amount_ex_gst

        amount_gst = self.amount_gst

        amount_inc_gst = self.amount_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "product": product,
            "quantity": quantity,
            "from": from_,
            "to": to,
            "amountExGst": amount_ex_gst,
            "amountGst": amount_gst,
            "amountIncGst": amount_inc_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.voice_plan_change_preview_lines_item_product import VoicePlanChangePreviewLinesItemProduct # noqa: PLC0415
        d = dict(src_dict)
        kind = check_voice_plan_change_preview_lines_item_kind(d.pop("kind"))




        product = VoicePlanChangePreviewLinesItemProduct.from_dict(d.pop("product"))




        quantity = d.pop("quantity")

        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        amount_ex_gst = d.pop("amountExGst")

        amount_gst = d.pop("amountGst")

        amount_inc_gst = d.pop("amountIncGst")

        voice_plan_change_preview_lines_item = cls(
            kind=kind,
            product=product,
            quantity=quantity,
            from_=from_,
            to=to,
            amount_ex_gst=amount_ex_gst,
            amount_gst=amount_gst,
            amount_inc_gst=amount_inc_gst,
        )


        voice_plan_change_preview_lines_item.additional_properties = d
        return voice_plan_change_preview_lines_item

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
