from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_trunk_event_data_service_type import check_webhook_trunk_event_data_service_type
from ..models.webhook_trunk_event_data_service_type import WebhookTrunkEventDataServiceType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookTrunkEventData")



@_attrs_define
class WebhookTrunkEventData:
    """ 
        Attributes:
            service_type (WebhookTrunkEventDataServiceType):
            service_id (str): The trunk's `sipUsername`, or its `id` when it has no SIP credential. Example: trunk123456.
            trunk_id (UUID): The trunk's `id`, which every trunk has.
            last_seen_at (datetime.datetime): When the trunk was last registered or sending OPTIONS. On `trunk.down` that is
                when it went quiet.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | Unset): Your own key-value pairs on this object. You can set at most 20 keys. Each key can
                be up to 40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send
                them back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or
                null to clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
     """

    service_type: WebhookTrunkEventDataServiceType
    service_id: str
    trunk_id: UUID
    last_seen_at: datetime.datetime
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        service_type: str = self.service_type

        service_id = self.service_id

        trunk_id = str(self.trunk_id)

        last_seen_at = self.last_seen_at.isoformat()

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceId": service_id,
            "trunkId": trunk_id,
            "lastSeenAt": last_seen_at,
        })
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        service_type = check_webhook_trunk_event_data_service_type(d.pop("serviceType"))




        service_id = d.pop("serviceId")

        trunk_id = UUID(d.pop("trunkId"))




        last_seen_at = datetime.datetime.fromisoformat(d.pop("lastSeenAt"))




        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata,  Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)




        webhook_trunk_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            trunk_id=trunk_id,
            last_seen_at=last_seen_at,
            external_ref=external_ref,
            metadata=metadata,
        )


        webhook_trunk_event_data.additional_properties = d
        return webhook_trunk_event_data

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
