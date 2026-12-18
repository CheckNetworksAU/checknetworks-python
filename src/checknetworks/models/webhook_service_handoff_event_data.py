from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_service_handoff_event_data_change import check_webhook_service_handoff_event_data_change
from ..models.webhook_service_handoff_event_data_change import WebhookServiceHandoffEventDataChange
from ..models.webhook_service_handoff_event_data_path_status import check_webhook_service_handoff_event_data_path_status
from ..models.webhook_service_handoff_event_data_path_status import WebhookServiceHandoffEventDataPathStatus
from ..models.webhook_service_handoff_event_data_service_type import check_webhook_service_handoff_event_data_service_type
from ..models.webhook_service_handoff_event_data_service_type import WebhookServiceHandoffEventDataServiceType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookServiceHandoffEventData")



@_attrs_define
class WebhookServiceHandoffEventData:
    """ 
        Attributes:
            service_type (WebhookServiceHandoffEventDataServiceType):
            service_id (str): The service id used by the data endpoints. Example: AVC000123456789.
            external_ref (None | str): Your own reference for this object, such as your customer or job id. It saves you
                keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on your
                account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a trunk
                and a VPN user. Trunks, residential lines and Teams Direct Routing services count as one kind, so a trunk and a
                line cannot share one either. A port in takes one too, kept for the port. The list's `externalRef` filter
                matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an SMS sender request
                when you ask for the sender. Send null to clear it. Null when none is set. Example: CUST-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            interconnect_id (None | UUID): The interconnect the service is handed off on, as `GET /data/interconnects` names
                it.
            billing_starts_on (datetime.date | None): The day billing starts, or started: the day a device is first seen on
                it, or 10 business days after its path is applied, whichever is first. Null while its path is not applied.
            occurred_at (datetime.datetime): When the step happened.
            change (WebhookServiceHandoffEventDataChange | Unset): `service.handoffPathChanged` only. `applied`: its path to
                your interconnect is in place. `live`: a device was first seen on your side of it. `failed`: we could not apply
                its path; we try again every 15 minutes.
            path_status (WebhookServiceHandoffEventDataPathStatus | Unset): `service.handoffPathChanged` only. Its path
                status after the change, as `handoff.pathStatus` on `GET /data/services/{ref}` reads it.
     """

    service_type: WebhookServiceHandoffEventDataServiceType
    service_id: str
    external_ref: None | str
    metadata: Metadata
    interconnect_id: None | UUID
    billing_starts_on: datetime.date | None
    occurred_at: datetime.datetime
    change: WebhookServiceHandoffEventDataChange | Unset = UNSET
    path_status: WebhookServiceHandoffEventDataPathStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        service_type: str = self.service_type

        service_id = self.service_id

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        interconnect_id: None | str
        if isinstance(self.interconnect_id, UUID):
            interconnect_id = str(self.interconnect_id)
        else:
            interconnect_id = self.interconnect_id

        billing_starts_on: None | str
        if isinstance(self.billing_starts_on, datetime.date):
            billing_starts_on = self.billing_starts_on.isoformat()
        else:
            billing_starts_on = self.billing_starts_on

        occurred_at = self.occurred_at.isoformat()

        change: str | Unset = UNSET
        if not isinstance(self.change, Unset):
            change = self.change


        path_status: str | Unset = UNSET
        if not isinstance(self.path_status, Unset):
            path_status = self.path_status



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceType": service_type,
            "serviceId": service_id,
            "externalRef": external_ref,
            "metadata": metadata,
            "interconnectId": interconnect_id,
            "billingStartsOn": billing_starts_on,
            "occurredAt": occurred_at,
        })
        if change is not UNSET:
            field_dict["change"] = change
        if path_status is not UNSET:
            field_dict["pathStatus"] = path_status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        service_type = check_webhook_service_handoff_event_data_service_type(d.pop("serviceType"))




        service_id = d.pop("serviceId")

        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_interconnect_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                interconnect_id_type_0 = UUID(data)



                return interconnect_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        interconnect_id = _parse_interconnect_id(d.pop("interconnectId"))


        def _parse_billing_starts_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_starts_on_type_0 = datetime.date.fromisoformat(data)



                return billing_starts_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        billing_starts_on = _parse_billing_starts_on(d.pop("billingStartsOn"))


        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        _change = d.pop("change", UNSET)
        change: WebhookServiceHandoffEventDataChange | Unset
        if isinstance(_change,  Unset):
            change = UNSET
        else:
            change = check_webhook_service_handoff_event_data_change(_change)




        _path_status = d.pop("pathStatus", UNSET)
        path_status: WebhookServiceHandoffEventDataPathStatus | Unset
        if isinstance(_path_status,  Unset):
            path_status = UNSET
        else:
            path_status = check_webhook_service_handoff_event_data_path_status(_path_status)




        webhook_service_handoff_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            external_ref=external_ref,
            metadata=metadata,
            interconnect_id=interconnect_id,
            billing_starts_on=billing_starts_on,
            occurred_at=occurred_at,
            change=change,
            path_status=path_status,
        )


        webhook_service_handoff_event_data.additional_properties = d
        return webhook_service_handoff_event_data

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
