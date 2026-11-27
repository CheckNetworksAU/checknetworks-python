from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_appointment_appointment_history_item_appointment_slot_history import OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistory
  from ..models.opticomm_appointment_appointment_history_item_reason_code_history import OpticommAppointmentAppointmentHistoryItemReasonCodeHistory





T = TypeVar("T", bound="OpticommAppointmentAppointmentHistoryItem")



@_attrs_define
class OpticommAppointmentAppointmentHistoryItem:
    """ 
        Attributes:
            reason_code_history (OpticommAppointmentAppointmentHistoryItemReasonCodeHistory | Unset):
            last_update_history (str | Unset):
            status_history (str | Unset):
            appointment_slot_history (OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistory | Unset):
     """

    reason_code_history: OpticommAppointmentAppointmentHistoryItemReasonCodeHistory | Unset = UNSET
    last_update_history: str | Unset = UNSET
    status_history: str | Unset = UNSET
    appointment_slot_history: OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistory | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_appointment_appointment_history_item_appointment_slot_history import OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistory # noqa: PLC0415
        from ..models.opticomm_appointment_appointment_history_item_reason_code_history import OpticommAppointmentAppointmentHistoryItemReasonCodeHistory # noqa: PLC0415
        reason_code_history: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason_code_history, Unset):
            reason_code_history = self.reason_code_history.to_dict()

        last_update_history = self.last_update_history

        status_history = self.status_history

        appointment_slot_history: dict[str, Any] | Unset = UNSET
        if not isinstance(self.appointment_slot_history, Unset):
            appointment_slot_history = self.appointment_slot_history.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if reason_code_history is not UNSET:
            field_dict["reasonCodeHistory"] = reason_code_history
        if last_update_history is not UNSET:
            field_dict["lastUpdateHistory"] = last_update_history
        if status_history is not UNSET:
            field_dict["statusHistory"] = status_history
        if appointment_slot_history is not UNSET:
            field_dict["appointmentSlotHistory"] = appointment_slot_history

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_appointment_appointment_history_item_appointment_slot_history import OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistory # noqa: PLC0415
        from ..models.opticomm_appointment_appointment_history_item_reason_code_history import OpticommAppointmentAppointmentHistoryItemReasonCodeHistory # noqa: PLC0415
        d = dict(src_dict)
        _reason_code_history = d.pop("reasonCodeHistory", UNSET)
        reason_code_history: OpticommAppointmentAppointmentHistoryItemReasonCodeHistory | Unset
        if isinstance(_reason_code_history,  Unset):
            reason_code_history = UNSET
        else:
            reason_code_history = OpticommAppointmentAppointmentHistoryItemReasonCodeHistory.from_dict(_reason_code_history)




        last_update_history = d.pop("lastUpdateHistory", UNSET)

        status_history = d.pop("statusHistory", UNSET)

        _appointment_slot_history = d.pop("appointmentSlotHistory", UNSET)
        appointment_slot_history: OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistory | Unset
        if isinstance(_appointment_slot_history,  Unset):
            appointment_slot_history = UNSET
        else:
            appointment_slot_history = OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistory.from_dict(_appointment_slot_history)




        opticomm_appointment_appointment_history_item = cls(
            reason_code_history=reason_code_history,
            last_update_history=last_update_history,
            status_history=status_history,
            appointment_slot_history=appointment_slot_history,
        )


        opticomm_appointment_appointment_history_item.additional_properties = d
        return opticomm_appointment_appointment_history_item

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
