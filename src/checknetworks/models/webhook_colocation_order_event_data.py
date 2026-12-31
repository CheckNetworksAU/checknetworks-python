from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.colocation_sell_unit import check_colocation_sell_unit
from ..models.colocation_sell_unit import ColocationSellUnit
from ..models.webhook_colocation_order_event_data_previous_status_type_1 import check_webhook_colocation_order_event_data_previous_status_type_1
from ..models.webhook_colocation_order_event_data_previous_status_type_1 import WebhookColocationOrderEventDataPreviousStatusType1
from ..models.webhook_colocation_order_event_data_previous_status_type_2_type_1 import check_webhook_colocation_order_event_data_previous_status_type_2_type_1
from ..models.webhook_colocation_order_event_data_previous_status_type_2_type_1 import WebhookColocationOrderEventDataPreviousStatusType2Type1
from ..models.webhook_colocation_order_event_data_previous_status_type_3_type_1 import check_webhook_colocation_order_event_data_previous_status_type_3_type_1
from ..models.webhook_colocation_order_event_data_previous_status_type_3_type_1 import WebhookColocationOrderEventDataPreviousStatusType3Type1
from ..models.webhook_colocation_order_event_data_status import check_webhook_colocation_order_event_data_status
from ..models.webhook_colocation_order_event_data_status import WebhookColocationOrderEventDataStatus
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0
  from ..models.metadata import Metadata
  from ..models.service_type_0 import ServiceType0





T = TypeVar("T", bound="WebhookColocationOrderEventData")



@_attrs_define
class WebhookColocationOrderEventData:
    """ 
        Attributes:
            order_id (UUID): The order's id, as `GET /colocation/orders/{id}` takes it.
            status (WebhookColocationOrderEventDataStatus): Where the order is now. `submitted` when you place it,
                `fulfilled` when we assign its rack space and the service is created, and `cancelled` when it will not go ahead.
            previous_status (None | WebhookColocationOrderEventDataPreviousStatusType1 |
                WebhookColocationOrderEventDataPreviousStatusType2Type1 |
                WebhookColocationOrderEventDataPreviousStatusType3Type1): Where it was before. Null when the order was just
                placed.
            site (ColocationSiteReferenceType0 | None): The site, by its code.
            sell_unit (ColocationSellUnit): The tier: a full rack, a half rack, or 1, 2, 4 or 10 rack units. Full and half
                racks are priced by quote. Example: ru2.
            service (None | ServiceType0): The service the order became, or null until we fulfil it.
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
            end_user (None | str): The end user the order is for, by number, or null when it names none. Example: 100042.
            at (datetime.datetime): When the order's status changed.
     """

    order_id: UUID
    status: WebhookColocationOrderEventDataStatus
    previous_status: None | WebhookColocationOrderEventDataPreviousStatusType1 | WebhookColocationOrderEventDataPreviousStatusType2Type1 | WebhookColocationOrderEventDataPreviousStatusType3Type1
    site: ColocationSiteReferenceType0 | None
    sell_unit: ColocationSellUnit
    service: None | ServiceType0
    external_ref: None | str
    metadata: Metadata
    end_user: None | str
    at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0 # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.service_type_0 import ServiceType0 # noqa: PLC0415
        order_id = str(self.order_id)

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

        site: dict[str, Any] | None
        if isinstance(self.site, ColocationSiteReferenceType0):
            site = self.site.to_dict()
        else:
            site = self.site

        sell_unit: str = self.sell_unit

        service: dict[str, Any] | None
        if isinstance(self.service, ServiceType0):
            service = self.service.to_dict()
        else:
            service = self.service

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        end_user: None | str
        end_user = self.end_user

        at = self.at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "status": status,
            "previousStatus": previous_status,
            "site": site,
            "sellUnit": sell_unit,
            "service": service,
            "externalRef": external_ref,
            "metadata": metadata,
            "endUser": end_user,
            "at": at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0 # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.service_type_0 import ServiceType0 # noqa: PLC0415
        d = dict(src_dict)
        order_id = UUID(d.pop("orderId"))




        status = check_webhook_colocation_order_event_data_status(d.pop("status"))




        def _parse_previous_status(data: object) -> None | WebhookColocationOrderEventDataPreviousStatusType1 | WebhookColocationOrderEventDataPreviousStatusType2Type1 | WebhookColocationOrderEventDataPreviousStatusType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_status_type_1 = check_webhook_colocation_order_event_data_previous_status_type_1(data)



                return previous_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_status_type_2_type_1 = check_webhook_colocation_order_event_data_previous_status_type_2_type_1(data)



                return previous_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_status_type_3_type_1 = check_webhook_colocation_order_event_data_previous_status_type_3_type_1(data)



                return previous_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookColocationOrderEventDataPreviousStatusType1 | WebhookColocationOrderEventDataPreviousStatusType2Type1 | WebhookColocationOrderEventDataPreviousStatusType3Type1, data)

        previous_status = _parse_previous_status(d.pop("previousStatus"))


        def _parse_site(data: object) -> ColocationSiteReferenceType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_colocation_site_reference_type_0 = ColocationSiteReferenceType0.from_dict(data)



                return componentsschemas_colocation_site_reference_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ColocationSiteReferenceType0 | None, data)

        site = _parse_site(d.pop("site"))


        sell_unit = check_colocation_sell_unit(d.pop("sellUnit"))




        def _parse_service(data: object) -> None | ServiceType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemasservice_type_0 = ServiceType0.from_dict(data)



                return componentsschemasservice_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServiceType0, data)

        service = _parse_service(d.pop("service"))


        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        at = datetime.datetime.fromisoformat(d.pop("at"))




        webhook_colocation_order_event_data = cls(
            order_id=order_id,
            status=status,
            previous_status=previous_status,
            site=site,
            sell_unit=sell_unit,
            service=service,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            at=at,
        )


        webhook_colocation_order_event_data.additional_properties = d
        return webhook_colocation_order_event_data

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
