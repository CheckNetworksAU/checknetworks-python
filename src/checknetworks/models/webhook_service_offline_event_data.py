from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_service_offline_event_data_service_type import check_webhook_service_offline_event_data_service_type
from ..models.webhook_service_offline_event_data_service_type import WebhookServiceOfflineEventDataServiceType
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookServiceOfflineEventData")



@_attrs_define
class WebhookServiceOfflineEventData:
    """ 
        Attributes:
            service_type (WebhookServiceOfflineEventDataServiceType):
            service_id (str): The service id used by the data endpoints. Example: AVC000123456789.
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
            last_seen_at (datetime.datetime | None): When the service was last heard: its last RADIUS session's end or last
                update, or for a layer 2 handoff when a device was last seen on it. On `service.offline` that is when it went
                quiet, at least 10 minutes before. On `service.online`, the session that brought it back.
     """

    service_type: WebhookServiceOfflineEventDataServiceType
    service_id: str
    external_ref: None | str
    metadata: Metadata
    last_seen_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        service_type: str = self.service_type

        service_id = self.service_id

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = self.last_seen_at.isoformat()
        else:
            last_seen_at = self.last_seen_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceId": service_id,
            "externalRef": external_ref,
            "metadata": metadata,
            "lastSeenAt": last_seen_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        service_type = check_webhook_service_offline_event_data_service_type(d.pop("serviceType"))




        service_id = d.pop("serviceId")

        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_last_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen_at = _parse_last_seen_at(d.pop("lastSeenAt"))


        webhook_service_offline_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            external_ref=external_ref,
            metadata=metadata,
            last_seen_at=last_seen_at,
        )


        webhook_service_offline_event_data.additional_properties = d
        return webhook_service_offline_event_data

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
