from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_order_status import check_transit_order_status
from ..models.transit_order_status import TransitOrderStatus
from ..models.webhook_transit_order_event_data_previous_status_type_1 import check_webhook_transit_order_event_data_previous_status_type_1
from ..models.webhook_transit_order_event_data_previous_status_type_1 import WebhookTransitOrderEventDataPreviousStatusType1
from ..models.webhook_transit_order_event_data_previous_status_type_2_type_1 import check_webhook_transit_order_event_data_previous_status_type_2_type_1
from ..models.webhook_transit_order_event_data_previous_status_type_2_type_1 import WebhookTransitOrderEventDataPreviousStatusType2Type1
from ..models.webhook_transit_order_event_data_previous_status_type_3_type_1 import check_webhook_transit_order_event_data_previous_status_type_3_type_1
from ..models.webhook_transit_order_event_data_previous_status_type_3_type_1 import WebhookTransitOrderEventDataPreviousStatusType3Type1
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookTransitOrderEventData")



@_attrs_define
class WebhookTransitOrderEventData:
    """ 
        Attributes:
            order_id (UUID): The order's id, as `GET /transit/orders/{orderId}` takes it.
            order_reference (str):  Example: TRO-7K2M9Q.
            status (TransitOrderStatus): Where an IP transit order is. `awaiting_approval` is an order for a port faster
                than 10G that has no price for your account yet: nothing is built until we approve it, which places it, or
                decline it, which cancels it with `declinedReason`. `placed`, then `validating` while we check it, `staging`
                while we set up our side, `awaiting_connection` until you connect, `connected` once we see your side, and
                `completed` once the service is live. `exception` means our staff are looking at it, and `cancelled` that it
                will not go ahead.
            previous_status (None | WebhookTransitOrderEventDataPreviousStatusType1 |
                WebhookTransitOrderEventDataPreviousStatusType2Type1 | WebhookTransitOrderEventDataPreviousStatusType3Type1):
                Where it was before, as `status` reads. Null when the order was just placed.
            declined_reason (None | str): Why we declined an order held for approval, when we did. Null otherwise.
            service_number (None | str): The service the order became, once we have set it up, as `GET
                /transit/services/{serviceNumber}` takes it. Example: IPT612021859279.
            external_ref (None | str): Your own reference for this object, such as your customer or job id. It saves you
                keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on your
                account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a trunk
                and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count as one
                kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The list's
                `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an
                SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            at (datetime.datetime): When the order's status changed.
     """

    order_id: UUID
    order_reference: str
    status: TransitOrderStatus
    previous_status: None | WebhookTransitOrderEventDataPreviousStatusType1 | WebhookTransitOrderEventDataPreviousStatusType2Type1 | WebhookTransitOrderEventDataPreviousStatusType3Type1
    declined_reason: None | str
    service_number: None | str
    external_ref: None | str
    metadata: Metadata
    at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        order_id = str(self.order_id)

        order_reference = self.order_reference

        status: str = self.status

        previous_status: None | str
        if isinstance(self.previous_status, str):
            previous_status = self.previous_status
        elif isinstance(self.previous_status, str):
            previous_status = self.previous_status
        elif isinstance(self.previous_status, str):
            previous_status = self.previous_status
        else:
            previous_status = self.previous_status

        declined_reason: None | str
        declined_reason = self.declined_reason

        service_number: None | str
        service_number = self.service_number

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        at = self.at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "orderReference": order_reference,
            "status": status,
            "previousStatus": previous_status,
            "declinedReason": declined_reason,
            "serviceNumber": service_number,
            "externalRef": external_ref,
            "metadata": metadata,
            "at": at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        order_id = UUID(d.pop("orderId"))




        order_reference = d.pop("orderReference")

        status = check_transit_order_status(d.pop("status"))




        def _parse_previous_status(data: object) -> None | WebhookTransitOrderEventDataPreviousStatusType1 | WebhookTransitOrderEventDataPreviousStatusType2Type1 | WebhookTransitOrderEventDataPreviousStatusType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_status_type_1 = check_webhook_transit_order_event_data_previous_status_type_1(data)



                return previous_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_status_type_2_type_1 = check_webhook_transit_order_event_data_previous_status_type_2_type_1(data)



                return previous_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_status_type_3_type_1 = check_webhook_transit_order_event_data_previous_status_type_3_type_1(data)



                return previous_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookTransitOrderEventDataPreviousStatusType1 | WebhookTransitOrderEventDataPreviousStatusType2Type1 | WebhookTransitOrderEventDataPreviousStatusType3Type1, data)

        previous_status = _parse_previous_status(d.pop("previousStatus"))


        def _parse_declined_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        declined_reason = _parse_declined_reason(d.pop("declinedReason"))


        def _parse_service_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_number = _parse_service_number(d.pop("serviceNumber"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        at = datetime.datetime.fromisoformat(d.pop("at"))




        webhook_transit_order_event_data = cls(
            order_id=order_id,
            order_reference=order_reference,
            status=status,
            previous_status=previous_status,
            declined_reason=declined_reason,
            service_number=service_number,
            external_ref=external_ref,
            metadata=metadata,
            at=at,
        )


        webhook_transit_order_event_data.additional_properties = d
        return webhook_transit_order_event_data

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
