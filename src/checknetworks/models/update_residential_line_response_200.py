from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.residential_line import ResidentialLine
  from ..models.safety_number_change import SafetyNumberChange
  from ..models.voice_plan_change_preview import VoicePlanChangePreview





T = TypeVar("T", bound="UpdateResidentialLineResponse200")



@_attrs_define
class UpdateResidentialLineResponse200:
    """ 
        Attributes:
            result (ResidentialLine | Unset):
            plan_change (VoicePlanChangePreview | Unset): What a SIP trunk or residential line plan change bills, and when
                it takes effect. A change that takes effect today is billed pro rata on your next invoice: a charge for the new
                plan's days left in the month, and a credit for the unused days of a plan already charged for the month. A trunk
                downgrade takes effect on the 1st and bills nothing before then. Amounts are in dollars. A credit is negative.
            safety_number_change (SafetyNumberChange | Unset): A residential line's number changed for a safety reason. No
                charge is raised for it. The old number is released, and its billing stops.
     """

    result: ResidentialLine | Unset = UNSET
    plan_change: VoicePlanChangePreview | Unset = UNSET
    safety_number_change: SafetyNumberChange | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.residential_line import ResidentialLine # noqa: PLC0415
        from ..models.safety_number_change import SafetyNumberChange # noqa: PLC0415
        from ..models.voice_plan_change_preview import VoicePlanChangePreview # noqa: PLC0415
        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        plan_change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plan_change, Unset):
            plan_change = self.plan_change.to_dict()

        safety_number_change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.safety_number_change, Unset):
            safety_number_change = self.safety_number_change.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if result is not UNSET:
            field_dict["result"] = result
        if plan_change is not UNSET:
            field_dict["planChange"] = plan_change
        if safety_number_change is not UNSET:
            field_dict["safetyNumberChange"] = safety_number_change

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.residential_line import ResidentialLine # noqa: PLC0415
        from ..models.safety_number_change import SafetyNumberChange # noqa: PLC0415
        from ..models.voice_plan_change_preview import VoicePlanChangePreview # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: ResidentialLine | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = ResidentialLine.from_dict(_result)




        _plan_change = d.pop("planChange", UNSET)
        plan_change: VoicePlanChangePreview | Unset
        if isinstance(_plan_change,  Unset):
            plan_change = UNSET
        else:
            plan_change = VoicePlanChangePreview.from_dict(_plan_change)




        _safety_number_change = d.pop("safetyNumberChange", UNSET)
        safety_number_change: SafetyNumberChange | Unset
        if isinstance(_safety_number_change,  Unset):
            safety_number_change = UNSET
        else:
            safety_number_change = SafetyNumberChange.from_dict(_safety_number_change)




        update_residential_line_response_200 = cls(
            result=result,
            plan_change=plan_change,
            safety_number_change=safety_number_change,
        )


        update_residential_line_response_200.additional_properties = d
        return update_residential_line_response_200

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
