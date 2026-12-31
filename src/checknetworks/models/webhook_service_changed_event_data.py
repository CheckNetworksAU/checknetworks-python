from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_service_changed_event_data_changed_by import check_webhook_service_changed_event_data_changed_by
from ..models.webhook_service_changed_event_data_changed_by import WebhookServiceChangedEventDataChangedBy
from ..models.webhook_service_changed_event_data_service_type import check_webhook_service_changed_event_data_service_type
from ..models.webhook_service_changed_event_data_service_type import WebhookServiceChangedEventDataServiceType
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.webhook_service_changed_event_data_changes_item import WebhookServiceChangedEventDataChangesItem





T = TypeVar("T", bound="WebhookServiceChangedEventData")



@_attrs_define
class WebhookServiceChangedEventData:
    """ 
        Attributes:
            service_type (WebhookServiceChangedEventDataServiceType):
            service_id (UUID): The service's id, as the other `service.*` events for it give it. Example:
                4a8c2e6f-1b3d-4f5a-9c7e-0d2b4f6a8c1e.
            service_number (str): The service, as `GET /transit/services/{serviceNumber}` takes it. Example:
                IPT612021859279.
            changes (list[WebhookServiceChangedEventDataChangesItem]): Each field that changed, with its value before and
                after. A field that did not change is not listed.
            changed_by (WebhookServiceChangedEventDataChangedBy): Who made the change: our staff, you in the portal, or you
                through the API.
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
            occurred_at (datetime.datetime): When the change was applied.
     """

    service_type: WebhookServiceChangedEventDataServiceType
    service_id: UUID
    service_number: str
    changes: list[WebhookServiceChangedEventDataChangesItem]
    changed_by: WebhookServiceChangedEventDataChangedBy
    external_ref: None | str
    metadata: Metadata
    occurred_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.webhook_service_changed_event_data_changes_item import WebhookServiceChangedEventDataChangesItem # noqa: PLC0415
        service_type: str = self.service_type

        service_id = str(self.service_id)

        service_number = self.service_number

        changes = []
        for changes_item_data in self.changes:
            changes_item = changes_item_data.to_dict()
            changes.append(changes_item)



        changed_by: str = self.changed_by

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        occurred_at = self.occurred_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceId": service_id,
            "serviceNumber": service_number,
            "changes": changes,
            "changedBy": changed_by,
            "externalRef": external_ref,
            "metadata": metadata,
            "occurredAt": occurred_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.webhook_service_changed_event_data_changes_item import WebhookServiceChangedEventDataChangesItem # noqa: PLC0415
        d = dict(src_dict)
        service_type = check_webhook_service_changed_event_data_service_type(d.pop("serviceType"))




        service_id = UUID(d.pop("serviceId"))




        service_number = d.pop("serviceNumber")

        changes = []
        _changes = d.pop("changes")
        for changes_item_data in (_changes):
            changes_item = WebhookServiceChangedEventDataChangesItem.from_dict(changes_item_data)



            changes.append(changes_item)


        changed_by = check_webhook_service_changed_event_data_changed_by(d.pop("changedBy"))




        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        webhook_service_changed_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            service_number=service_number,
            changes=changes,
            changed_by=changed_by,
            external_ref=external_ref,
            metadata=metadata,
            occurred_at=occurred_at,
        )


        webhook_service_changed_event_data.additional_properties = d
        return webhook_service_changed_event_data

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
