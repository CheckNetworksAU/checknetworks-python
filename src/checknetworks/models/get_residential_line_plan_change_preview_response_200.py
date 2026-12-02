from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.voice_plan_change_preview import VoicePlanChangePreview





T = TypeVar("T", bound="GetResidentialLinePlanChangePreviewResponse200")



@_attrs_define
class GetResidentialLinePlanChangePreviewResponse200:
    """ 
        Attributes:
            result (VoicePlanChangePreview): What a SIP trunk or residential line plan change bills, and when it takes
                effect. A change that takes effect today is billed pro rata on your next invoice: a charge for the new plan's
                days left in the month, and a credit for the unused days of a plan already charged for the month. A trunk
                downgrade takes effect on the 1st and bills nothing before then. Amounts are in dollars. A credit is negative.
     """

    result: VoicePlanChangePreview
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.voice_plan_change_preview import VoicePlanChangePreview # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.voice_plan_change_preview import VoicePlanChangePreview # noqa: PLC0415
        d = dict(src_dict)
        result = VoicePlanChangePreview.from_dict(d.pop("result"))




        get_residential_line_plan_change_preview_response_200 = cls(
            result=result,
        )


        get_residential_line_plan_change_preview_response_200.additional_properties = d
        return get_residential_line_plan_change_preview_response_200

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
