from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.opticomm_product_order_order_type import check_opticomm_product_order_order_type
from ..models.opticomm_product_order_order_type import OpticommProductOrderOrderType
from ..models.opticomm_product_order_state import check_opticomm_product_order_state
from ..models.opticomm_product_order_state import OpticommProductOrderState
from ..models.opticomm_product_order_sub_state import check_opticomm_product_order_sub_state
from ..models.opticomm_product_order_sub_state import OpticommProductOrderSubState
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.opticomm_product_order_appointment import OpticommProductOrderAppointment
  from ..models.opticomm_product_order_note_item import OpticommProductOrderNoteItem
  from ..models.opticomm_product_order_order_item import OpticommProductOrderOrderItem
  from ..models.opticomm_product_order_reason_code import OpticommProductOrderReasonCode
  from ..models.opticomm_product_order_related_place import OpticommProductOrderRelatedPlace
  from ..models.opticomm_realized_entry import OpticommRealizedEntry





T = TypeVar("T", bound="OpticommProductOrder")



@_attrs_define
class OpticommProductOrder:
    """ An Opticomm product order — the carrier's own `ProductOrder` document (npis-product-order), relayed as Opticomm
    produces it. Exactly two classes of difference from the carrier's response: Check Networks' account and interconnect
    identifiers are removed, and hyperlinks point at this API instead of the carrier. `externalId` carries YOUR
    reference (Check Networks holds its own reference with the carrier, so two customers can never collide on one
    value).

        Attributes:
            id (str | Unset): The Opticomm Order ID (OPO #) — the order key across this API. Example: OPO000000000000.
            href (str | Unset): Link to this order on the Check Networks API.
            order_type (OpticommProductOrderOrderType | Unset): The type of order: Connect a new service, Modify an existing
                service, or Disconnect an existing service.
            state (OpticommProductOrderState | Unset): The current state of the order, as per the Opticomm Product Order
                state model (verbatim — including the space in `In Progress`).
            sub_state (OpticommProductOrderSubState | Unset): The current substate, when Opticomm has the order Held or
                Pending.
            order_date (datetime.datetime | Unset): When the order was created.
            completion_date (datetime.datetime | None | Unset): When the order completed.
            planned_completion_date (datetime.date | None | Unset): The earliest completion date requested.
            external_id (str | Unset): Your reference, supplied when the order was created. Example: PO-2026-04821.
            reason_code (OpticommProductOrderReasonCode | Unset): The carrier's business-process event on the order, when
                one applies.
            note (list[OpticommProductOrderNoteItem] | Unset): Notes on the order, as the carrier holds them.
            appointment (OpticommProductOrderAppointment | Unset): The installation appointment attached to the order, if
                any.
            related_place (OpticommProductOrderRelatedPlace | Unset): The property the order is for.
            order_item (OpticommProductOrderOrderItem | Unset): The order line item.
            realized_resource (list[OpticommRealizedEntry] | Unset): The physical resources the order realises (NTD, NTD
                port).
            realized_service (list[OpticommRealizedEntry] | Unset): The access services the order realises.
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    order_type: OpticommProductOrderOrderType | Unset = UNSET
    state: OpticommProductOrderState | Unset = UNSET
    sub_state: OpticommProductOrderSubState | Unset = UNSET
    order_date: datetime.datetime | Unset = UNSET
    completion_date: datetime.datetime | None | Unset = UNSET
    planned_completion_date: datetime.date | None | Unset = UNSET
    external_id: str | Unset = UNSET
    reason_code: OpticommProductOrderReasonCode | Unset = UNSET
    note: list[OpticommProductOrderNoteItem] | Unset = UNSET
    appointment: OpticommProductOrderAppointment | Unset = UNSET
    related_place: OpticommProductOrderRelatedPlace | Unset = UNSET
    order_item: OpticommProductOrderOrderItem | Unset = UNSET
    realized_resource: list[OpticommRealizedEntry] | Unset = UNSET
    realized_service: list[OpticommRealizedEntry] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_product_order_appointment import OpticommProductOrderAppointment # noqa: PLC0415
        from ..models.opticomm_product_order_note_item import OpticommProductOrderNoteItem # noqa: PLC0415
        from ..models.opticomm_product_order_order_item import OpticommProductOrderOrderItem # noqa: PLC0415
        from ..models.opticomm_product_order_reason_code import OpticommProductOrderReasonCode # noqa: PLC0415
        from ..models.opticomm_product_order_related_place import OpticommProductOrderRelatedPlace # noqa: PLC0415
        from ..models.opticomm_realized_entry import OpticommRealizedEntry # noqa: PLC0415
        id = self.id

        href = self.href

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
            order_type = self.order_type


        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state


        sub_state: str | Unset = UNSET
        if not isinstance(self.sub_state, Unset):
            sub_state = self.sub_state


        order_date: str | Unset = UNSET
        if not isinstance(self.order_date, Unset):
            order_date = self.order_date.isoformat()

        completion_date: None | str | Unset
        if isinstance(self.completion_date, Unset):
            completion_date = UNSET
        elif isinstance(self.completion_date, datetime.datetime):
            completion_date = self.completion_date.isoformat()
        else:
            completion_date = self.completion_date

        planned_completion_date: None | str | Unset
        if isinstance(self.planned_completion_date, Unset):
            planned_completion_date = UNSET
        elif isinstance(self.planned_completion_date, datetime.date):
            planned_completion_date = self.planned_completion_date.isoformat()
        else:
            planned_completion_date = self.planned_completion_date

        external_id = self.external_id

        reason_code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.to_dict()

        note: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.note, Unset):
            note = []
            for note_item_data in self.note:
                note_item = note_item_data.to_dict()
                note.append(note_item)



        appointment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.appointment, Unset):
            appointment = self.appointment.to_dict()

        related_place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_place, Unset):
            related_place = self.related_place.to_dict()

        order_item: dict[str, Any] | Unset = UNSET
        if not isinstance(self.order_item, Unset):
            order_item = self.order_item.to_dict()

        realized_resource: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.realized_resource, Unset):
            realized_resource = []
            for realized_resource_item_data in self.realized_resource:
                realized_resource_item = realized_resource_item_data.to_dict()
                realized_resource.append(realized_resource_item)



        realized_service: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.realized_service, Unset):
            realized_service = []
            for realized_service_item_data in self.realized_service:
                realized_service_item = realized_service_item_data.to_dict()
                realized_service.append(realized_service_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if state is not UNSET:
            field_dict["state"] = state
        if sub_state is not UNSET:
            field_dict["subState"] = sub_state
        if order_date is not UNSET:
            field_dict["orderDate"] = order_date
        if completion_date is not UNSET:
            field_dict["completionDate"] = completion_date
        if planned_completion_date is not UNSET:
            field_dict["plannedCompletionDate"] = planned_completion_date
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if note is not UNSET:
            field_dict["note"] = note
        if appointment is not UNSET:
            field_dict["appointment"] = appointment
        if related_place is not UNSET:
            field_dict["relatedPlace"] = related_place
        if order_item is not UNSET:
            field_dict["orderItem"] = order_item
        if realized_resource is not UNSET:
            field_dict["realizedResource"] = realized_resource
        if realized_service is not UNSET:
            field_dict["realizedService"] = realized_service

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_product_order_appointment import OpticommProductOrderAppointment # noqa: PLC0415
        from ..models.opticomm_product_order_note_item import OpticommProductOrderNoteItem # noqa: PLC0415
        from ..models.opticomm_product_order_order_item import OpticommProductOrderOrderItem # noqa: PLC0415
        from ..models.opticomm_product_order_reason_code import OpticommProductOrderReasonCode # noqa: PLC0415
        from ..models.opticomm_product_order_related_place import OpticommProductOrderRelatedPlace # noqa: PLC0415
        from ..models.opticomm_realized_entry import OpticommRealizedEntry # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        _order_type = d.pop("orderType", UNSET)
        order_type: OpticommProductOrderOrderType | Unset
        if isinstance(_order_type,  Unset):
            order_type = UNSET
        else:
            order_type = check_opticomm_product_order_order_type(_order_type)




        _state = d.pop("state", UNSET)
        state: OpticommProductOrderState | Unset
        if isinstance(_state,  Unset):
            state = UNSET
        else:
            state = check_opticomm_product_order_state(_state)




        _sub_state = d.pop("subState", UNSET)
        sub_state: OpticommProductOrderSubState | Unset
        if isinstance(_sub_state,  Unset):
            sub_state = UNSET
        else:
            sub_state = check_opticomm_product_order_sub_state(_sub_state)




        _order_date = d.pop("orderDate", UNSET)
        order_date: datetime.datetime | Unset
        if isinstance(_order_date,  Unset):
            order_date = UNSET
        else:
            order_date = datetime.datetime.fromisoformat(_order_date)




        def _parse_completion_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completion_date_type_0 = datetime.datetime.fromisoformat(data)



                return completion_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completion_date = _parse_completion_date(d.pop("completionDate", UNSET))


        def _parse_planned_completion_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                planned_completion_date_type_0 = datetime.date.fromisoformat(data)



                return planned_completion_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        planned_completion_date = _parse_planned_completion_date(d.pop("plannedCompletionDate", UNSET))


        external_id = d.pop("externalId", UNSET)

        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: OpticommProductOrderReasonCode | Unset
        if isinstance(_reason_code,  Unset):
            reason_code = UNSET
        else:
            reason_code = OpticommProductOrderReasonCode.from_dict(_reason_code)




        _note = d.pop("note", UNSET)
        note: list[OpticommProductOrderNoteItem] | Unset = UNSET
        if _note is not UNSET:
            note = []
            for note_item_data in _note:
                note_item = OpticommProductOrderNoteItem.from_dict(note_item_data)



                note.append(note_item)


        _appointment = d.pop("appointment", UNSET)
        appointment: OpticommProductOrderAppointment | Unset
        if isinstance(_appointment,  Unset):
            appointment = UNSET
        else:
            appointment = OpticommProductOrderAppointment.from_dict(_appointment)




        _related_place = d.pop("relatedPlace", UNSET)
        related_place: OpticommProductOrderRelatedPlace | Unset
        if isinstance(_related_place,  Unset):
            related_place = UNSET
        else:
            related_place = OpticommProductOrderRelatedPlace.from_dict(_related_place)




        _order_item = d.pop("orderItem", UNSET)
        order_item: OpticommProductOrderOrderItem | Unset
        if isinstance(_order_item,  Unset):
            order_item = UNSET
        else:
            order_item = OpticommProductOrderOrderItem.from_dict(_order_item)




        _realized_resource = d.pop("realizedResource", UNSET)
        realized_resource: list[OpticommRealizedEntry] | Unset = UNSET
        if _realized_resource is not UNSET:
            realized_resource = []
            for realized_resource_item_data in _realized_resource:
                realized_resource_item = OpticommRealizedEntry.from_dict(realized_resource_item_data)



                realized_resource.append(realized_resource_item)


        _realized_service = d.pop("realizedService", UNSET)
        realized_service: list[OpticommRealizedEntry] | Unset = UNSET
        if _realized_service is not UNSET:
            realized_service = []
            for realized_service_item_data in _realized_service:
                realized_service_item = OpticommRealizedEntry.from_dict(realized_service_item_data)



                realized_service.append(realized_service_item)


        opticomm_product_order = cls(
            id=id,
            href=href,
            order_type=order_type,
            state=state,
            sub_state=sub_state,
            order_date=order_date,
            completion_date=completion_date,
            planned_completion_date=planned_completion_date,
            external_id=external_id,
            reason_code=reason_code,
            note=note,
            appointment=appointment,
            related_place=related_place,
            order_item=order_item,
            realized_resource=realized_resource,
            realized_service=realized_service,
        )


        opticomm_product_order.additional_properties = d
        return opticomm_product_order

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
