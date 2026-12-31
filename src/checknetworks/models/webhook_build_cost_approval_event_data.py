from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_build_cost_approval_event_data_currency import check_webhook_build_cost_approval_event_data_currency
from ..models.webhook_build_cost_approval_event_data_currency import WebhookBuildCostApprovalEventDataCurrency
from ..models.webhook_build_cost_approval_event_data_order_type import check_webhook_build_cost_approval_event_data_order_type
from ..models.webhook_build_cost_approval_event_data_order_type import WebhookBuildCostApprovalEventDataOrderType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookBuildCostApprovalEventData")



@_attrs_define
class WebhookBuildCostApprovalEventData:
    """ 
        Attributes:
            order_id (UUID): The Enterprise Ethernet order's id, as `id` on `GET /nbn/enterprise-ethernet/orders/{orderId}`.
            order_type (WebhookBuildCostApprovalEventDataOrderType): Always `enterpriseEthernet`.
            id (UUID): The approval's id, as `id` in the order's `buildCostApproval`. The approve and decline paths take it.
            currency (WebhookBuildCostApprovalEventDataCurrency): Always `AUD`.
            quoted_cost_ex_gst (str): The build cost agreed until now, ex GST. Example: 4500.00.
            revised_cost_ex_gst (str): The build cost NBN now asks, ex GST. It replaces the quoted cost. Example: 7200.00.
            respond_by (datetime.datetime): Answer before this, or the order is cancelled.
            note (str | Unset): What our staff say about it, when they add a note.
            order_reference (str | Unset): Your own reference for the order, when it has one.
            external_ref (str | Unset): Your externalRef on the order. Absent when none is set.
            requested_at (datetime.datetime | Unset): When we asked you to approve it.
     """

    order_id: UUID
    order_type: WebhookBuildCostApprovalEventDataOrderType
    id: UUID
    currency: WebhookBuildCostApprovalEventDataCurrency
    quoted_cost_ex_gst: str
    revised_cost_ex_gst: str
    respond_by: datetime.datetime
    note: str | Unset = UNSET
    order_reference: str | Unset = UNSET
    external_ref: str | Unset = UNSET
    requested_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = str(self.order_id)

        order_type: str = self.order_type

        id = str(self.id)

        currency: str = self.currency

        quoted_cost_ex_gst = self.quoted_cost_ex_gst

        revised_cost_ex_gst = self.revised_cost_ex_gst

        respond_by = self.respond_by.isoformat()

        note = self.note

        order_reference = self.order_reference

        external_ref = self.external_ref

        requested_at: str | Unset = UNSET
        if not isinstance(self.requested_at, Unset):
            requested_at = self.requested_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "orderType": order_type,
            "id": id,
            "currency": currency,
            "quotedCostExGst": quoted_cost_ex_gst,
            "revisedCostExGst": revised_cost_ex_gst,
            "respondBy": respond_by,
        })
        if note is not UNSET:
            field_dict["note"] = note
        if order_reference is not UNSET:
            field_dict["orderReference"] = order_reference
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = UUID(d.pop("orderId"))




        order_type = check_webhook_build_cost_approval_event_data_order_type(d.pop("orderType"))




        id = UUID(d.pop("id"))




        currency = check_webhook_build_cost_approval_event_data_currency(d.pop("currency"))




        quoted_cost_ex_gst = d.pop("quotedCostExGst")

        revised_cost_ex_gst = d.pop("revisedCostExGst")

        respond_by = datetime.datetime.fromisoformat(d.pop("respondBy"))




        note = d.pop("note", UNSET)

        order_reference = d.pop("orderReference", UNSET)

        external_ref = d.pop("externalRef", UNSET)

        _requested_at = d.pop("requestedAt", UNSET)
        requested_at: datetime.datetime | Unset
        if isinstance(_requested_at,  Unset):
            requested_at = UNSET
        else:
            requested_at = datetime.datetime.fromisoformat(_requested_at)




        webhook_build_cost_approval_event_data = cls(
            order_id=order_id,
            order_type=order_type,
            id=id,
            currency=currency,
            quoted_cost_ex_gst=quoted_cost_ex_gst,
            revised_cost_ex_gst=revised_cost_ex_gst,
            respond_by=respond_by,
            note=note,
            order_reference=order_reference,
            external_ref=external_ref,
            requested_at=requested_at,
        )


        webhook_build_cost_approval_event_data.additional_properties = d
        return webhook_build_cost_approval_event_data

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
