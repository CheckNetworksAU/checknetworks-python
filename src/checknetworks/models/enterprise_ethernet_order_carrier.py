from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.enterprise_ethernet_order_carrier_notes_item import EnterpriseEthernetOrderCarrierNotesItem
  from ..models.enterprise_ethernet_order_carrier_steps_item import EnterpriseEthernetOrderCarrierStepsItem





T = TypeVar("T", bound="EnterpriseEthernetOrderCarrier")



@_attrs_define
class EnterpriseEthernetOrderCarrier:
    """ What the carrier tells us about the order once we have placed it.

        Attributes:
            committed_delivery_date (datetime.date | None):
            revised_delivery_date (datetime.date | None): Set when the carrier has moved the delivery date.
            amend_point_of_no_return (datetime.datetime | None): After this the carrier takes no change to the order.
            cancel_point_of_no_return (datetime.datetime | None): After this the carrier may still charge for a cancelled
                order.
            cancel_point_of_no_return_passed (bool):
            steps (list[EnterpriseEthernetOrderCarrierStepsItem]): Every step, oldest first, ours and then the carrier's.
            notes (list[EnterpriseEthernetOrderCarrierNotesItem]):
     """

    committed_delivery_date: datetime.date | None
    revised_delivery_date: datetime.date | None
    amend_point_of_no_return: datetime.datetime | None
    cancel_point_of_no_return: datetime.datetime | None
    cancel_point_of_no_return_passed: bool
    steps: list[EnterpriseEthernetOrderCarrierStepsItem]
    notes: list[EnterpriseEthernetOrderCarrierNotesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.enterprise_ethernet_order_carrier_notes_item import EnterpriseEthernetOrderCarrierNotesItem # noqa: PLC0415
        from ..models.enterprise_ethernet_order_carrier_steps_item import EnterpriseEthernetOrderCarrierStepsItem # noqa: PLC0415
        committed_delivery_date: None | str
        if isinstance(self.committed_delivery_date, datetime.date):
            committed_delivery_date = self.committed_delivery_date.isoformat()
        else:
            committed_delivery_date = self.committed_delivery_date

        revised_delivery_date: None | str
        if isinstance(self.revised_delivery_date, datetime.date):
            revised_delivery_date = self.revised_delivery_date.isoformat()
        else:
            revised_delivery_date = self.revised_delivery_date

        amend_point_of_no_return: None | str
        if isinstance(self.amend_point_of_no_return, datetime.datetime):
            amend_point_of_no_return = self.amend_point_of_no_return.isoformat()
        else:
            amend_point_of_no_return = self.amend_point_of_no_return

        cancel_point_of_no_return: None | str
        if isinstance(self.cancel_point_of_no_return, datetime.datetime):
            cancel_point_of_no_return = self.cancel_point_of_no_return.isoformat()
        else:
            cancel_point_of_no_return = self.cancel_point_of_no_return

        cancel_point_of_no_return_passed = self.cancel_point_of_no_return_passed

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)



        notes = []
        for notes_item_data in self.notes:
            notes_item = notes_item_data.to_dict()
            notes.append(notes_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "committedDeliveryDate": committed_delivery_date,
            "revisedDeliveryDate": revised_delivery_date,
            "amendPointOfNoReturn": amend_point_of_no_return,
            "cancelPointOfNoReturn": cancel_point_of_no_return,
            "cancelPointOfNoReturnPassed": cancel_point_of_no_return_passed,
            "steps": steps,
            "notes": notes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.enterprise_ethernet_order_carrier_notes_item import EnterpriseEthernetOrderCarrierNotesItem # noqa: PLC0415
        from ..models.enterprise_ethernet_order_carrier_steps_item import EnterpriseEthernetOrderCarrierStepsItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_committed_delivery_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                committed_delivery_date_type_0 = datetime.date.fromisoformat(data)



                return committed_delivery_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        committed_delivery_date = _parse_committed_delivery_date(d.pop("committedDeliveryDate"))


        def _parse_revised_delivery_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revised_delivery_date_type_0 = datetime.date.fromisoformat(data)



                return revised_delivery_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        revised_delivery_date = _parse_revised_delivery_date(d.pop("revisedDeliveryDate"))


        def _parse_amend_point_of_no_return(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                amend_point_of_no_return_type_0 = datetime.datetime.fromisoformat(data)



                return amend_point_of_no_return_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        amend_point_of_no_return = _parse_amend_point_of_no_return(d.pop("amendPointOfNoReturn"))


        def _parse_cancel_point_of_no_return(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancel_point_of_no_return_type_0 = datetime.datetime.fromisoformat(data)



                return cancel_point_of_no_return_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        cancel_point_of_no_return = _parse_cancel_point_of_no_return(d.pop("cancelPointOfNoReturn"))


        cancel_point_of_no_return_passed = d.pop("cancelPointOfNoReturnPassed")

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in (_steps):
            steps_item = EnterpriseEthernetOrderCarrierStepsItem.from_dict(steps_item_data)



            steps.append(steps_item)


        notes = []
        _notes = d.pop("notes")
        for notes_item_data in (_notes):
            notes_item = EnterpriseEthernetOrderCarrierNotesItem.from_dict(notes_item_data)



            notes.append(notes_item)


        enterprise_ethernet_order_carrier = cls(
            committed_delivery_date=committed_delivery_date,
            revised_delivery_date=revised_delivery_date,
            amend_point_of_no_return=amend_point_of_no_return,
            cancel_point_of_no_return=cancel_point_of_no_return,
            cancel_point_of_no_return_passed=cancel_point_of_no_return_passed,
            steps=steps,
            notes=notes,
        )


        enterprise_ethernet_order_carrier.additional_properties = d
        return enterprise_ethernet_order_carrier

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
