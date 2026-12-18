from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.product_order_order_type import check_product_order_order_type
from ..models.product_order_order_type import ProductOrderOrderType
from ..models.product_order_state import check_product_order_state
from ..models.product_order_state import ProductOrderState
from ..models.product_order_sub_state import check_product_order_sub_state
from ..models.product_order_sub_state import ProductOrderSubState
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.appointment_reference import AppointmentReference
  from ..models.dispatch_details import DispatchDetails
  from ..models.note import Note
  from ..models.order_item import OrderItem
  from ..models.quote_reference import QuoteReference
  from ..models.reason_code import ReasonCode
  from ..models.related_place import RelatedPlace





T = TypeVar("T", bound="ProductOrder")



@_attrs_define
class ProductOrder:
    """ 
        Attributes:
            id (str | Unset): The unique NBN Order ID. While nbn does not hold the order, it is one of our PNDs. That is the
                case when the order is Acknowledged before it reaches nbn (held for its provisioning request, or on its way), or
                is PendingReview.
            href (str | Unset): Link to this order on this API.
            order_type (ProductOrderOrderType | Unset): The type of order. It is Connect a new service, Modify an existing
                service, or Disconnect an existing service. Example: Connect.
            state (ProductOrderState | Unset): The current state of the order, from the nbn Product Order state model, plus
                one state of ours. `PendingReview` means the order passed our checks but nbn could not accept it as we sent it.
                The fault is ours and we need nothing from you. We correct and resubmit it. Until nbn gives it an Order ID, its
                id is one of our PNDs. `GET /nbn/orders/product/{orderId}` accepts the PND, and keeps accepting it afterwards.
                The order ends `Cancelled` if it cannot be placed. A genuine refusal is never `PendingReview`. Examples are
                informed consent not evidenced, or no NTD capacity. The order is refused with a 422. Example: Acknowledged.
            sub_state (ProductOrderSubState | Unset): The current substate of the order as per the nbn Product Order state
                model. An order we hold for its provisioning request is "Acknowledged" and "Pending" until the provisioning call
                places it with nbn. Example: Held.
            order_date (datetime.datetime | Unset): Date when the order was created
            completion_date (datetime.datetime | Unset): Date when the order was completed
            planned_completion_date (datetime.datetime | Unset): Date when all appointments and the order expected to be
                completed
            planned_expiry_date (datetime.datetime | Unset): When time to complete the assistance requested is required by
            dispatch_details (DispatchDetails | Unset):
            interaction_count (int | Unset): Contains the number of Request More Time extensions successfully requested to
                date.
            reason_code (ReasonCode | Unset):
            note (list[Note] | Unset):
            infrastructure_planned_date (datetime.datetime | Unset): Date when the infrastructure will be available
            appointment (AppointmentReference | Unset):
            related_place (RelatedPlace | Unset):
            quote (QuoteReference | Unset):
            order_item (OrderItem | Unset):
            realized_resource (list[OrderItem] | Unset):
            realized_service (list[OrderItem] | Unset):
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    order_type: ProductOrderOrderType | Unset = UNSET
    state: ProductOrderState | Unset = UNSET
    sub_state: ProductOrderSubState | Unset = UNSET
    order_date: datetime.datetime | Unset = UNSET
    completion_date: datetime.datetime | Unset = UNSET
    planned_completion_date: datetime.datetime | Unset = UNSET
    planned_expiry_date: datetime.datetime | Unset = UNSET
    dispatch_details: DispatchDetails | Unset = UNSET
    interaction_count: int | Unset = UNSET
    reason_code: ReasonCode | Unset = UNSET
    note: list[Note] | Unset = UNSET
    infrastructure_planned_date: datetime.datetime | Unset = UNSET
    appointment: AppointmentReference | Unset = UNSET
    related_place: RelatedPlace | Unset = UNSET
    quote: QuoteReference | Unset = UNSET
    order_item: OrderItem | Unset = UNSET
    realized_resource: list[OrderItem] | Unset = UNSET
    realized_service: list[OrderItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.appointment_reference import AppointmentReference # noqa: PLC0415
        from ..models.dispatch_details import DispatchDetails # noqa: PLC0415
        from ..models.note import Note # noqa: PLC0415
        from ..models.order_item import OrderItem # noqa: PLC0415
        from ..models.quote_reference import QuoteReference # noqa: PLC0415
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        from ..models.related_place import RelatedPlace # noqa: PLC0415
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

        completion_date: str | Unset = UNSET
        if not isinstance(self.completion_date, Unset):
            completion_date = self.completion_date.isoformat()

        planned_completion_date: str | Unset = UNSET
        if not isinstance(self.planned_completion_date, Unset):
            planned_completion_date = self.planned_completion_date.isoformat()

        planned_expiry_date: str | Unset = UNSET
        if not isinstance(self.planned_expiry_date, Unset):
            planned_expiry_date = self.planned_expiry_date.isoformat()

        dispatch_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dispatch_details, Unset):
            dispatch_details = self.dispatch_details.to_dict()

        interaction_count = self.interaction_count

        reason_code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.to_dict()

        note: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.note, Unset):
            note = []
            for note_item_data in self.note:
                note_item = note_item_data.to_dict()
                note.append(note_item)



        infrastructure_planned_date: str | Unset = UNSET
        if not isinstance(self.infrastructure_planned_date, Unset):
            infrastructure_planned_date = self.infrastructure_planned_date.isoformat()

        appointment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.appointment, Unset):
            appointment = self.appointment.to_dict()

        related_place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_place, Unset):
            related_place = self.related_place.to_dict()

        quote: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quote, Unset):
            quote = self.quote.to_dict()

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
        if planned_expiry_date is not UNSET:
            field_dict["plannedExpiryDate"] = planned_expiry_date
        if dispatch_details is not UNSET:
            field_dict["dispatchDetails"] = dispatch_details
        if interaction_count is not UNSET:
            field_dict["interactionCount"] = interaction_count
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if note is not UNSET:
            field_dict["note"] = note
        if infrastructure_planned_date is not UNSET:
            field_dict["infrastructurePlannedDate"] = infrastructure_planned_date
        if appointment is not UNSET:
            field_dict["appointment"] = appointment
        if related_place is not UNSET:
            field_dict["relatedPlace"] = related_place
        if quote is not UNSET:
            field_dict["quote"] = quote
        if order_item is not UNSET:
            field_dict["orderItem"] = order_item
        if realized_resource is not UNSET:
            field_dict["realizedResource"] = realized_resource
        if realized_service is not UNSET:
            field_dict["realizedService"] = realized_service

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.appointment_reference import AppointmentReference # noqa: PLC0415
        from ..models.dispatch_details import DispatchDetails # noqa: PLC0415
        from ..models.note import Note # noqa: PLC0415
        from ..models.order_item import OrderItem # noqa: PLC0415
        from ..models.quote_reference import QuoteReference # noqa: PLC0415
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        from ..models.related_place import RelatedPlace # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        _order_type = d.pop("orderType", UNSET)
        order_type: ProductOrderOrderType | Unset
        if isinstance(_order_type,  Unset):
            order_type = UNSET
        else:
            order_type = check_product_order_order_type(_order_type)




        _state = d.pop("state", UNSET)
        state: ProductOrderState | Unset
        if isinstance(_state,  Unset):
            state = UNSET
        else:
            state = check_product_order_state(_state)




        _sub_state = d.pop("subState", UNSET)
        sub_state: ProductOrderSubState | Unset
        if isinstance(_sub_state,  Unset):
            sub_state = UNSET
        else:
            sub_state = check_product_order_sub_state(_sub_state)




        _order_date = d.pop("orderDate", UNSET)
        order_date: datetime.datetime | Unset
        if isinstance(_order_date,  Unset):
            order_date = UNSET
        else:
            order_date = datetime.datetime.fromisoformat(_order_date)




        _completion_date = d.pop("completionDate", UNSET)
        completion_date: datetime.datetime | Unset
        if isinstance(_completion_date,  Unset):
            completion_date = UNSET
        else:
            completion_date = datetime.datetime.fromisoformat(_completion_date)




        _planned_completion_date = d.pop("plannedCompletionDate", UNSET)
        planned_completion_date: datetime.datetime | Unset
        if isinstance(_planned_completion_date,  Unset):
            planned_completion_date = UNSET
        else:
            planned_completion_date = datetime.datetime.fromisoformat(_planned_completion_date)




        _planned_expiry_date = d.pop("plannedExpiryDate", UNSET)
        planned_expiry_date: datetime.datetime | Unset
        if isinstance(_planned_expiry_date,  Unset):
            planned_expiry_date = UNSET
        else:
            planned_expiry_date = datetime.datetime.fromisoformat(_planned_expiry_date)




        _dispatch_details = d.pop("dispatchDetails", UNSET)
        dispatch_details: DispatchDetails | Unset
        if isinstance(_dispatch_details,  Unset):
            dispatch_details = UNSET
        else:
            dispatch_details = DispatchDetails.from_dict(_dispatch_details)




        interaction_count = d.pop("interactionCount", UNSET)

        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: ReasonCode | Unset
        if isinstance(_reason_code,  Unset):
            reason_code = UNSET
        else:
            reason_code = ReasonCode.from_dict(_reason_code)




        _note = d.pop("note", UNSET)
        note: list[Note] | Unset = UNSET
        if _note is not UNSET:
            note = []
            for note_item_data in _note:
                note_item = Note.from_dict(note_item_data)



                note.append(note_item)


        _infrastructure_planned_date = d.pop("infrastructurePlannedDate", UNSET)
        infrastructure_planned_date: datetime.datetime | Unset
        if isinstance(_infrastructure_planned_date,  Unset):
            infrastructure_planned_date = UNSET
        else:
            infrastructure_planned_date = datetime.datetime.fromisoformat(_infrastructure_planned_date)




        _appointment = d.pop("appointment", UNSET)
        appointment: AppointmentReference | Unset
        if isinstance(_appointment,  Unset):
            appointment = UNSET
        else:
            appointment = AppointmentReference.from_dict(_appointment)




        _related_place = d.pop("relatedPlace", UNSET)
        related_place: RelatedPlace | Unset
        if isinstance(_related_place,  Unset):
            related_place = UNSET
        else:
            related_place = RelatedPlace.from_dict(_related_place)




        _quote = d.pop("quote", UNSET)
        quote: QuoteReference | Unset
        if isinstance(_quote,  Unset):
            quote = UNSET
        else:
            quote = QuoteReference.from_dict(_quote)




        _order_item = d.pop("orderItem", UNSET)
        order_item: OrderItem | Unset
        if isinstance(_order_item,  Unset):
            order_item = UNSET
        else:
            order_item = OrderItem.from_dict(_order_item)




        _realized_resource = d.pop("realizedResource", UNSET)
        realized_resource: list[OrderItem] | Unset = UNSET
        if _realized_resource is not UNSET:
            realized_resource = []
            for realized_resource_item_data in _realized_resource:
                realized_resource_item = OrderItem.from_dict(realized_resource_item_data)



                realized_resource.append(realized_resource_item)


        _realized_service = d.pop("realizedService", UNSET)
        realized_service: list[OrderItem] | Unset = UNSET
        if _realized_service is not UNSET:
            realized_service = []
            for realized_service_item_data in _realized_service:
                realized_service_item = OrderItem.from_dict(realized_service_item_data)



                realized_service.append(realized_service_item)


        product_order = cls(
            id=id,
            href=href,
            order_type=order_type,
            state=state,
            sub_state=sub_state,
            order_date=order_date,
            completion_date=completion_date,
            planned_completion_date=planned_completion_date,
            planned_expiry_date=planned_expiry_date,
            dispatch_details=dispatch_details,
            interaction_count=interaction_count,
            reason_code=reason_code,
            note=note,
            infrastructure_planned_date=infrastructure_planned_date,
            appointment=appointment,
            related_place=related_place,
            quote=quote,
            order_item=order_item,
            realized_resource=realized_resource,
            realized_service=realized_service,
        )


        product_order.additional_properties = d
        return product_order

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
