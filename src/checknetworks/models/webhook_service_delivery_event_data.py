from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_service_delivery_event_data_service_type import check_webhook_service_delivery_event_data_service_type
from ..models.webhook_service_delivery_event_data_service_type import WebhookServiceDeliveryEventDataServiceType
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.data_service_delivery import DataServiceDelivery
  from ..models.webhook_service_delivery_event_data_metadata import WebhookServiceDeliveryEventDataMetadata





T = TypeVar("T", bound="WebhookServiceDeliveryEventData")



@_attrs_define
class WebhookServiceDeliveryEventData:
    """ 
        Attributes:
            service_type (WebhookServiceDeliveryEventDataServiceType):
            service_id (str): The service id used by the data endpoints. Example: AVC000123456789.
            from_ (DataServiceDelivery): Where a data service is delivered. `internet`: it ends on our network with our
                addresses. `layer2`: it is handed off on one of your interconnects, on `tag`. `network` (not available yet, with
                private networks): it is a site of one of your private networks. `none`: delivered at layer 2 but nowhere yet,
                as a site removed from its network leaves it. `carrier`: bought at layer 3, so the carrier delivers it and it
                can't be moved.
            to (DataServiceDelivery): Where a data service is delivered. `internet`: it ends on our network with our
                addresses. `layer2`: it is handed off on one of your interconnects, on `tag`. `network` (not available yet, with
                private networks): it is a site of one of your private networks. `none`: delivered at layer 2 but nowhere yet,
                as a site removed from its network leaves it. `carrier`: bought at layer 3, so the carrier delivers it and it
                can't be moved.
            external_ref (None | str | Unset): Your own reference for the service, if you set one.
            metadata (WebhookServiceDeliveryEventDataMetadata | Unset): Your own metadata on the service.
            reason (str | Unset): Why it moved, as the other `service.*` events say it.
            source (str | Unset): Who moved it, as the other `service.*` events say it.
            effective_at (datetime.datetime | Unset):
     """

    service_type: WebhookServiceDeliveryEventDataServiceType
    service_id: str
    from_: DataServiceDelivery
    to: DataServiceDelivery
    external_ref: None | str | Unset = UNSET
    metadata: WebhookServiceDeliveryEventDataMetadata | Unset = UNSET
    reason: str | Unset = UNSET
    source: str | Unset = UNSET
    effective_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_delivery import DataServiceDelivery # noqa: PLC0415
        from ..models.webhook_service_delivery_event_data_metadata import WebhookServiceDeliveryEventDataMetadata # noqa: PLC0415
        service_type: str = self.service_type

        service_id = self.service_id

        from_ = self.from_.to_dict()

        to = self.to.to_dict()

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        reason = self.reason

        source = self.source

        effective_at: str | Unset = UNSET
        if not isinstance(self.effective_at, Unset):
            effective_at = self.effective_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceId": service_id,
            "from": from_,
            "to": to,
        })
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if reason is not UNSET:
            field_dict["reason"] = reason
        if source is not UNSET:
            field_dict["source"] = source
        if effective_at is not UNSET:
            field_dict["effectiveAt"] = effective_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_delivery import DataServiceDelivery # noqa: PLC0415
        from ..models.webhook_service_delivery_event_data_metadata import WebhookServiceDeliveryEventDataMetadata # noqa: PLC0415
        d = dict(src_dict)
        service_type = check_webhook_service_delivery_event_data_service_type(d.pop("serviceType"))




        service_id = d.pop("serviceId")

        from_ = DataServiceDelivery.from_dict(d.pop("from"))




        to = DataServiceDelivery.from_dict(d.pop("to"))




        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        _metadata = d.pop("metadata", UNSET)
        metadata: WebhookServiceDeliveryEventDataMetadata | Unset
        if isinstance(_metadata,  Unset):
            metadata = UNSET
        else:
            metadata = WebhookServiceDeliveryEventDataMetadata.from_dict(_metadata)




        reason = d.pop("reason", UNSET)

        source = d.pop("source", UNSET)

        _effective_at = d.pop("effectiveAt", UNSET)
        effective_at: datetime.datetime | Unset
        if isinstance(_effective_at,  Unset):
            effective_at = UNSET
        else:
            effective_at = datetime.datetime.fromisoformat(_effective_at)




        webhook_service_delivery_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            from_=from_,
            to=to,
            external_ref=external_ref,
            metadata=metadata,
            reason=reason,
            source=source,
            effective_at=effective_at,
        )


        webhook_service_delivery_event_data.additional_properties = d
        return webhook_service_delivery_event_data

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
