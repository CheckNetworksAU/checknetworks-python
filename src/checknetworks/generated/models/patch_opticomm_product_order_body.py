from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.patch_opticomm_product_order_body_appointment import PatchOpticommProductOrderBodyAppointment
  from ..models.patch_opticomm_product_order_body_reason_code import PatchOpticommProductOrderBodyReasonCode





T = TypeVar("T", bound="PatchOpticommProductOrderBody")



@_attrs_define
class PatchOpticommProductOrderBody:
    """ At least one amendment key is required.

        Attributes:
            appointment (PatchOpticommProductOrderBodyAppointment | Unset):
            note (str | Unset):
            reason_code (PatchOpticommProductOrderBodyReasonCode | Unset):
            planned_completion_date (datetime.date | Unset):
            external_id (str | Unset):
     """

    appointment: PatchOpticommProductOrderBodyAppointment | Unset = UNSET
    note: str | Unset = UNSET
    reason_code: PatchOpticommProductOrderBodyReasonCode | Unset = UNSET
    planned_completion_date: datetime.date | Unset = UNSET
    external_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.patch_opticomm_product_order_body_appointment import PatchOpticommProductOrderBodyAppointment # noqa: PLC0415
        from ..models.patch_opticomm_product_order_body_reason_code import PatchOpticommProductOrderBodyReasonCode # noqa: PLC0415
        appointment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.appointment, Unset):
            appointment = self.appointment.to_dict()

        note = self.note

        reason_code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.to_dict()

        planned_completion_date: str | Unset = UNSET
        if not isinstance(self.planned_completion_date, Unset):
            planned_completion_date = self.planned_completion_date.isoformat()

        external_id = self.external_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if appointment is not UNSET:
            field_dict["appointment"] = appointment
        if note is not UNSET:
            field_dict["note"] = note
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if planned_completion_date is not UNSET:
            field_dict["plannedCompletionDate"] = planned_completion_date
        if external_id is not UNSET:
            field_dict["externalId"] = external_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.patch_opticomm_product_order_body_appointment import PatchOpticommProductOrderBodyAppointment # noqa: PLC0415
        from ..models.patch_opticomm_product_order_body_reason_code import PatchOpticommProductOrderBodyReasonCode # noqa: PLC0415
        d = dict(src_dict)
        _appointment = d.pop("appointment", UNSET)
        appointment: PatchOpticommProductOrderBodyAppointment | Unset
        if isinstance(_appointment,  Unset):
            appointment = UNSET
        else:
            appointment = PatchOpticommProductOrderBodyAppointment.from_dict(_appointment)




        note = d.pop("note", UNSET)

        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: PatchOpticommProductOrderBodyReasonCode | Unset
        if isinstance(_reason_code,  Unset):
            reason_code = UNSET
        else:
            reason_code = PatchOpticommProductOrderBodyReasonCode.from_dict(_reason_code)




        _planned_completion_date = d.pop("plannedCompletionDate", UNSET)
        planned_completion_date: datetime.date | Unset
        if isinstance(_planned_completion_date,  Unset):
            planned_completion_date = UNSET
        else:
            planned_completion_date = datetime.date.fromisoformat(_planned_completion_date)




        external_id = d.pop("externalId", UNSET)

        patch_opticomm_product_order_body = cls(
            appointment=appointment,
            note=note,
            reason_code=reason_code,
            planned_completion_date=planned_completion_date,
            external_id=external_id,
        )


        patch_opticomm_product_order_body.additional_properties = d
        return patch_opticomm_product_order_body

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
