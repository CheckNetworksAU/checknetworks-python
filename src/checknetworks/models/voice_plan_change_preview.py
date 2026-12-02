from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_plan_change_preview_direction import check_voice_plan_change_preview_direction
from ..models.voice_plan_change_preview_direction import VoicePlanChangePreviewDirection
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.voice_plan_change_preview_lines_item import VoicePlanChangePreviewLinesItem





T = TypeVar("T", bound="VoicePlanChangePreview")



@_attrs_define
class VoicePlanChangePreview:
    """ What a SIP trunk or residential line plan change bills, and when it takes effect. A change that takes effect today
    is billed pro rata on your next invoice: a charge for the new plan's days left in the month, and a credit for the
    unused days of a plan already charged for the month. A trunk downgrade takes effect on the 1st and bills nothing
    before then. Amounts are in dollars. A credit is negative.

        Attributes:
            direction (VoicePlanChangePreviewDirection):
            applied_immediately (bool): True when the change takes effect when it is made. A trunk downgrade waits for the
                1st.
            effective_on (datetime.date):
            currency (str):  Example: AUD.
            charge_ex_gst (str): The net of `lines` on your next invoice. Negative is a credit. Example: 16.13.
            charge_gst (str):
            charge_inc_gst (str):
            monthly_before_ex_gst (str): The monthly price before the change.
            monthly_before_gst (str):
            monthly_before_inc_gst (str):
            monthly_after_ex_gst (str): The monthly price after the change, charged from the next month.
            monthly_after_gst (str):
            monthly_after_inc_gst (str):
            lines (list[VoicePlanChangePreviewLinesItem]):
     """

    direction: VoicePlanChangePreviewDirection
    applied_immediately: bool
    effective_on: datetime.date
    currency: str
    charge_ex_gst: str
    charge_gst: str
    charge_inc_gst: str
    monthly_before_ex_gst: str
    monthly_before_gst: str
    monthly_before_inc_gst: str
    monthly_after_ex_gst: str
    monthly_after_gst: str
    monthly_after_inc_gst: str
    lines: list[VoicePlanChangePreviewLinesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.voice_plan_change_preview_lines_item import VoicePlanChangePreviewLinesItem # noqa: PLC0415
        direction: str = self.direction

        applied_immediately = self.applied_immediately

        effective_on = self.effective_on.isoformat()

        currency = self.currency

        charge_ex_gst = self.charge_ex_gst

        charge_gst = self.charge_gst

        charge_inc_gst = self.charge_inc_gst

        monthly_before_ex_gst = self.monthly_before_ex_gst

        monthly_before_gst = self.monthly_before_gst

        monthly_before_inc_gst = self.monthly_before_inc_gst

        monthly_after_ex_gst = self.monthly_after_ex_gst

        monthly_after_gst = self.monthly_after_gst

        monthly_after_inc_gst = self.monthly_after_inc_gst

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "direction": direction,
            "appliedImmediately": applied_immediately,
            "effectiveOn": effective_on,
            "currency": currency,
            "chargeExGst": charge_ex_gst,
            "chargeGst": charge_gst,
            "chargeIncGst": charge_inc_gst,
            "monthlyBeforeExGst": monthly_before_ex_gst,
            "monthlyBeforeGst": monthly_before_gst,
            "monthlyBeforeIncGst": monthly_before_inc_gst,
            "monthlyAfterExGst": monthly_after_ex_gst,
            "monthlyAfterGst": monthly_after_gst,
            "monthlyAfterIncGst": monthly_after_inc_gst,
            "lines": lines,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.voice_plan_change_preview_lines_item import VoicePlanChangePreviewLinesItem # noqa: PLC0415
        d = dict(src_dict)
        direction = check_voice_plan_change_preview_direction(d.pop("direction"))




        applied_immediately = d.pop("appliedImmediately")

        effective_on = datetime.date.fromisoformat(d.pop("effectiveOn"))




        currency = d.pop("currency")

        charge_ex_gst = d.pop("chargeExGst")

        charge_gst = d.pop("chargeGst")

        charge_inc_gst = d.pop("chargeIncGst")

        monthly_before_ex_gst = d.pop("monthlyBeforeExGst")

        monthly_before_gst = d.pop("monthlyBeforeGst")

        monthly_before_inc_gst = d.pop("monthlyBeforeIncGst")

        monthly_after_ex_gst = d.pop("monthlyAfterExGst")

        monthly_after_gst = d.pop("monthlyAfterGst")

        monthly_after_inc_gst = d.pop("monthlyAfterIncGst")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in (_lines):
            lines_item = VoicePlanChangePreviewLinesItem.from_dict(lines_item_data)



            lines.append(lines_item)


        voice_plan_change_preview = cls(
            direction=direction,
            applied_immediately=applied_immediately,
            effective_on=effective_on,
            currency=currency,
            charge_ex_gst=charge_ex_gst,
            charge_gst=charge_gst,
            charge_inc_gst=charge_inc_gst,
            monthly_before_ex_gst=monthly_before_ex_gst,
            monthly_before_gst=monthly_before_gst,
            monthly_before_inc_gst=monthly_before_inc_gst,
            monthly_after_ex_gst=monthly_after_ex_gst,
            monthly_after_gst=monthly_after_gst,
            monthly_after_inc_gst=monthly_after_inc_gst,
            lines=lines,
        )


        voice_plan_change_preview.additional_properties = d
        return voice_plan_change_preview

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
