from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.opticomm_product_order_create_order_type import check_opticomm_product_order_create_order_type
from ..models.opticomm_product_order_create_order_type import OpticommProductOrderCreateOrderType
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.opticomm_product_order_create_appointment import OpticommProductOrderCreateAppointment
  from ..models.opticomm_product_order_create_order_item import OpticommProductOrderCreateOrderItem
  from ..models.opticomm_product_order_create_related_place import OpticommProductOrderCreateRelatedPlace
  from ..models.opticomm_realized_entry import OpticommRealizedEntry
  from ..models.transfer_authority import TransferAuthority





T = TypeVar("T", bound="OpticommProductOrderCreate")



@_attrs_define
class OpticommProductOrderCreate:
    """ The Opticomm `ProductOrder` create body, as the carrier's own API takes it. An integration built against npis-
    product-order submits the same document here. We set the carrier account fields ourselves. They are
    `billingAccount`, `accessSeekerContact`, `productOffering`, `relatedParty`, and interconnect identifiers such as
    `ovcId`. A request carrying any of them is rejected with `400`. We never silently override them. `externalId` is
    your reference. We present our own reference to the carrier.

        Attributes:
            order_type (OpticommProductOrderCreateOrderType): Connect a new service (including a Service Transfer), Modify
                an existing service's bandwidth product, or Disconnect an existing service. A Disconnect also needs the
                `data:delete` scope.
            external_id (str): Your reference for the order. Example: PO-2026-04821.
            planned_completion_date (datetime.date | Unset): The earliest completion date requested (optional).
            end_user (str | Unset): Optional, and for a Connect only. This is our end user number, not the carrier's. It is
                the number of the end user the order is for, as `POST /data/orders` takes it. The order and its service belong
                to that end user. With `orderItem.product.priorityAssist` "Yes", that end user's registration is the one that
                counts. An end user that is not on this account is refused with a 422 on `priorityAssist`, or on `endUser` when
                the flag is not set.
            transfer_information_given (bool | Unset): Ours, not the carrier's. Must be `true` on a Connect whose
                `orderItem.product` has a `transferType`: you have given the end customer the information about the transfer
                that the industry codes require: the request is checked first; their service may be interrupted or change; their
                current provider may charge them; what happens when the last occupant's service is still at the address, and the
                proofs of occupancy accepted; how long it takes, and how they will know it is done; and who to contact.
            transfer_authority (TransferAuthority | Unset): Who authorised a transfer, and how you checked them. The
                Telecommunications Consumer Protections Code has this record kept for at least two years, so we keep it with the
                order. It is never sent to the carrier. Do not send ID document numbers.
            related_place (OpticommProductOrderCreateRelatedPlace | Unset): The property (required for a Connect): the
                Opticomm Property ID.
            appointment (OpticommProductOrderCreateAppointment | Unset): A reserved appointment to attach (new installs
                require one).
            order_item (OpticommProductOrderCreateOrderItem | Unset): The order line item. A Connect carries the end-user
                facts; a Modify or Disconnect names the Product Instance (OPI #) in `product.id`.
            realized_resource (list[OpticommRealizedEntry] | Unset): Physical resource requests. A Connect may name the NTD
                port with productSpecification `OUID` and `portId`.
            realized_service (list[OpticommRealizedEntry] | Unset): Service requests. A Connect or Modify names the
                requested `bandwidthProfile`, which is the Bandwidth Product SKU, here.
     """

    order_type: OpticommProductOrderCreateOrderType
    external_id: str
    planned_completion_date: datetime.date | Unset = UNSET
    end_user: str | Unset = UNSET
    transfer_information_given: bool | Unset = UNSET
    transfer_authority: TransferAuthority | Unset = UNSET
    related_place: OpticommProductOrderCreateRelatedPlace | Unset = UNSET
    appointment: OpticommProductOrderCreateAppointment | Unset = UNSET
    order_item: OpticommProductOrderCreateOrderItem | Unset = UNSET
    realized_resource: list[OpticommRealizedEntry] | Unset = UNSET
    realized_service: list[OpticommRealizedEntry] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_product_order_create_appointment import OpticommProductOrderCreateAppointment # noqa: PLC0415
        from ..models.opticomm_product_order_create_order_item import OpticommProductOrderCreateOrderItem # noqa: PLC0415
        from ..models.opticomm_product_order_create_related_place import OpticommProductOrderCreateRelatedPlace # noqa: PLC0415
        from ..models.opticomm_realized_entry import OpticommRealizedEntry # noqa: PLC0415
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        order_type: str = self.order_type

        external_id = self.external_id

        planned_completion_date: str | Unset = UNSET
        if not isinstance(self.planned_completion_date, Unset):
            planned_completion_date = self.planned_completion_date.isoformat()

        end_user = self.end_user

        transfer_information_given = self.transfer_information_given

        transfer_authority: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transfer_authority, Unset):
            transfer_authority = self.transfer_authority.to_dict()

        related_place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_place, Unset):
            related_place = self.related_place.to_dict()

        appointment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.appointment, Unset):
            appointment = self.appointment.to_dict()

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
            "orderType": order_type,
            "externalId": external_id,
        })
        if planned_completion_date is not UNSET:
            field_dict["plannedCompletionDate"] = planned_completion_date
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if transfer_information_given is not UNSET:
            field_dict["transferInformationGiven"] = transfer_information_given
        if transfer_authority is not UNSET:
            field_dict["transferAuthority"] = transfer_authority
        if related_place is not UNSET:
            field_dict["relatedPlace"] = related_place
        if appointment is not UNSET:
            field_dict["appointment"] = appointment
        if order_item is not UNSET:
            field_dict["orderItem"] = order_item
        if realized_resource is not UNSET:
            field_dict["realizedResource"] = realized_resource
        if realized_service is not UNSET:
            field_dict["realizedService"] = realized_service

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_product_order_create_appointment import OpticommProductOrderCreateAppointment # noqa: PLC0415
        from ..models.opticomm_product_order_create_order_item import OpticommProductOrderCreateOrderItem # noqa: PLC0415
        from ..models.opticomm_product_order_create_related_place import OpticommProductOrderCreateRelatedPlace # noqa: PLC0415
        from ..models.opticomm_realized_entry import OpticommRealizedEntry # noqa: PLC0415
        from ..models.transfer_authority import TransferAuthority # noqa: PLC0415
        d = dict(src_dict)
        order_type = check_opticomm_product_order_create_order_type(d.pop("orderType"))




        external_id = d.pop("externalId")

        _planned_completion_date = d.pop("plannedCompletionDate", UNSET)
        planned_completion_date: datetime.date | Unset
        if isinstance(_planned_completion_date,  Unset):
            planned_completion_date = UNSET
        else:
            planned_completion_date = datetime.date.fromisoformat(_planned_completion_date)




        end_user = d.pop("endUser", UNSET)

        transfer_information_given = d.pop("transferInformationGiven", UNSET)

        _transfer_authority = d.pop("transferAuthority", UNSET)
        transfer_authority: TransferAuthority | Unset
        if isinstance(_transfer_authority,  Unset):
            transfer_authority = UNSET
        else:
            transfer_authority = TransferAuthority.from_dict(_transfer_authority)




        _related_place = d.pop("relatedPlace", UNSET)
        related_place: OpticommProductOrderCreateRelatedPlace | Unset
        if isinstance(_related_place,  Unset):
            related_place = UNSET
        else:
            related_place = OpticommProductOrderCreateRelatedPlace.from_dict(_related_place)




        _appointment = d.pop("appointment", UNSET)
        appointment: OpticommProductOrderCreateAppointment | Unset
        if isinstance(_appointment,  Unset):
            appointment = UNSET
        else:
            appointment = OpticommProductOrderCreateAppointment.from_dict(_appointment)




        _order_item = d.pop("orderItem", UNSET)
        order_item: OpticommProductOrderCreateOrderItem | Unset
        if isinstance(_order_item,  Unset):
            order_item = UNSET
        else:
            order_item = OpticommProductOrderCreateOrderItem.from_dict(_order_item)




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


        opticomm_product_order_create = cls(
            order_type=order_type,
            external_id=external_id,
            planned_completion_date=planned_completion_date,
            end_user=end_user,
            transfer_information_given=transfer_information_given,
            transfer_authority=transfer_authority,
            related_place=related_place,
            appointment=appointment,
            order_item=order_item,
            realized_resource=realized_resource,
            realized_service=realized_service,
        )


        opticomm_product_order_create.additional_properties = d
        return opticomm_product_order_create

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
