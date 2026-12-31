from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_service_event_data_disconnect_kind_type_1 import check_webhook_service_event_data_disconnect_kind_type_1
from ..models.webhook_service_event_data_disconnect_kind_type_1 import WebhookServiceEventDataDisconnectKindType1
from ..models.webhook_service_event_data_disconnect_kind_type_2_type_1 import check_webhook_service_event_data_disconnect_kind_type_2_type_1
from ..models.webhook_service_event_data_disconnect_kind_type_2_type_1 import WebhookServiceEventDataDisconnectKindType2Type1
from ..models.webhook_service_event_data_disconnect_kind_type_3_type_1 import check_webhook_service_event_data_disconnect_kind_type_3_type_1
from ..models.webhook_service_event_data_disconnect_kind_type_3_type_1 import WebhookServiceEventDataDisconnectKindType3Type1
from ..models.webhook_service_event_data_reason import check_webhook_service_event_data_reason
from ..models.webhook_service_event_data_reason import WebhookServiceEventDataReason
from ..models.webhook_service_event_data_service_type import check_webhook_service_event_data_service_type
from ..models.webhook_service_event_data_service_type import WebhookServiceEventDataServiceType
from ..models.webhook_service_event_data_source import check_webhook_service_event_data_source
from ..models.webhook_service_event_data_source import WebhookServiceEventDataSource
from ..models.webhook_service_event_data_status import check_webhook_service_event_data_status
from ..models.webhook_service_event_data_status import WebhookServiceEventDataStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="WebhookServiceEventData")



@_attrs_define
class WebhookServiceEventData:
    """ 
        Attributes:
            service_type (WebhookServiceEventDataServiceType | Unset): `data` for a data service (NBN, Opticomm), `voice`
                for a SIP trunk, `transit` for an IP transit circuit, `colocation` for a rack or part-rack with its power.
            service_id (str | Unset): How to address the service. For `data`, the service id used by the data endpoints. For
                `voice`, the trunk's `sipUsername`, or its `id` when it has no SIP credential. It is never a numeric id. For
                `transit` and `colocation`, the service's uuid, which is what the portal shows. Example: AVC000123456789.
            trunk_id (UUID | Unset): On a `voice` event only: the trunk's `id`, which every trunk has. Absent for other
                service types.
            service_number (str | Unset): On a `transit` event only: the service's number, as `GET
                /transit/services/{serviceNumber}` takes it. Absent for other service types. Example: IPT612021859279.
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
            end_user (None | str | Unset): On a `colocation` event only: the end user the service is for, by number, or null
                when it names none. Absent for other service types. Example: 100042.
            status (WebhookServiceEventDataStatus | Unset): Where the service ended up. `data` and `transit` services report
                `Live`. `voice` trunks and `colocation` services report `Active`. All four use `Suspended` and `Cancelled`.
            previous_status (None | str | Unset): Where it was before. Null when the service had no prior state, such as a
                newly provisioned service.
            reason (WebhookServiceEventDataReason | Unset): Why it changed. `nonPayment` is a suspension or restore under
                the payment rules. `fraud` or `scam` is a suspension our staff recorded as fraud or a scam, on you or one of
                your end users. It is also used for the lift. `customerRequest` is a change you asked for, such as a disconnect
                you ordered, a trunk you paused or an agreed hardship pause. `carrier` is a change the carrier made, such as a
                cease we did not order. `staff` is an operator hold or other staff action. A fraud cap on a trunk holds its
                international calls without changing the service, so it sends no `service.*` event. We may add more values.
                Treat one you do not know as `staff`. Example: nonPayment.
            source (WebhookServiceEventDataSource | Unset): Who made the change. `staff` is our staff. `wholesaler` is you,
                in the portal or this API. `carrier` is the carrier. `system` is the platform itself, such as the payment
                reminder ladder. Example: system.
            effective_at (datetime.datetime | Unset): When the change took effect. On `service.disconnected` for a data
                service, it is the carrier's own time when the carrier gave one.
            disconnect_kind (None | Unset | WebhookServiceEventDataDisconnectKindType1 |
                WebhookServiceEventDataDisconnectKindType2Type1 | WebhookServiceEventDataDisconnectKindType3Type1): On
                `service.disconnected` for a `data` service only: what the disconnection was. `transfer` means the service moved
                to another provider. We never say which provider. `transferReversal` means the transfer that brought you the
                service was reversed, so it went back to its previous provider. `other` is any other disconnection the carrier
                made. Null when the carrier did not say, or when you asked for the disconnect. Example: transfer.
            reversal_request_by (datetime.date | None | Unset): On `service.disconnected` for a `data` service only: the
                last day to ask for a transfer your end user did not authorise to be reversed. It is 20 business days after the
                transfer, ending at midnight in Sydney. Null unless `disconnectKind` is `transfer`. Example: 2026-02-03.
     """

    service_type: WebhookServiceEventDataServiceType | Unset = UNSET
    service_id: str | Unset = UNSET
    trunk_id: UUID | Unset = UNSET
    service_number: str | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    end_user: None | str | Unset = UNSET
    status: WebhookServiceEventDataStatus | Unset = UNSET
    previous_status: None | str | Unset = UNSET
    reason: WebhookServiceEventDataReason | Unset = UNSET
    source: WebhookServiceEventDataSource | Unset = UNSET
    effective_at: datetime.datetime | Unset = UNSET
    disconnect_kind: None | Unset | WebhookServiceEventDataDisconnectKindType1 | WebhookServiceEventDataDisconnectKindType2Type1 | WebhookServiceEventDataDisconnectKindType3Type1 = UNSET
    reversal_request_by: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        service_type: str | Unset = UNSET
        if not isinstance(self.service_type, Unset):
            service_type = self.service_type


        service_id = self.service_id

        trunk_id: str | Unset = UNSET
        if not isinstance(self.trunk_id, Unset):
            trunk_id = str(self.trunk_id)

        service_number = self.service_number

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        previous_status: None | str | Unset
        if isinstance(self.previous_status, Unset):
            previous_status = UNSET
        else:
            previous_status = self.previous_status

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason


        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source


        effective_at: str | Unset = UNSET
        if not isinstance(self.effective_at, Unset):
            effective_at = self.effective_at.isoformat()

        disconnect_kind: None | str | Unset
        if isinstance(self.disconnect_kind, Unset):
            disconnect_kind = UNSET
        elif isinstance(self.disconnect_kind, str):
            disconnect_kind = self.disconnect_kind
        elif isinstance(self.disconnect_kind, str):
            disconnect_kind = self.disconnect_kind
        elif isinstance(self.disconnect_kind, str):
            disconnect_kind = self.disconnect_kind
        else:
            disconnect_kind = self.disconnect_kind

        reversal_request_by: None | str | Unset
        if isinstance(self.reversal_request_by, Unset):
            reversal_request_by = UNSET
        elif isinstance(self.reversal_request_by, datetime.date):
            reversal_request_by = self.reversal_request_by.isoformat()
        else:
            reversal_request_by = self.reversal_request_by


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if trunk_id is not UNSET:
            field_dict["trunkId"] = trunk_id
        if service_number is not UNSET:
            field_dict["serviceNumber"] = service_number
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if status is not UNSET:
            field_dict["status"] = status
        if previous_status is not UNSET:
            field_dict["previousStatus"] = previous_status
        if reason is not UNSET:
            field_dict["reason"] = reason
        if source is not UNSET:
            field_dict["source"] = source
        if effective_at is not UNSET:
            field_dict["effectiveAt"] = effective_at
        if disconnect_kind is not UNSET:
            field_dict["disconnectKind"] = disconnect_kind
        if reversal_request_by is not UNSET:
            field_dict["reversalRequestBy"] = reversal_request_by

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        _service_type = d.pop("serviceType", UNSET)
        service_type: WebhookServiceEventDataServiceType | Unset
        if isinstance(_service_type,  Unset):
            service_type = UNSET
        else:
            service_type = check_webhook_service_event_data_service_type(_service_type)




        service_id = d.pop("serviceId", UNSET)

        _trunk_id = d.pop("trunkId", UNSET)
        trunk_id: UUID | Unset
        if isinstance(_trunk_id,  Unset):
            trunk_id = UNSET
        else:
            trunk_id = UUID(_trunk_id)




        service_number = d.pop("serviceNumber", UNSET)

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




        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        _status = d.pop("status", UNSET)
        status: WebhookServiceEventDataStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_webhook_service_event_data_status(_status)




        def _parse_previous_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_status = _parse_previous_status(d.pop("previousStatus", UNSET))


        _reason = d.pop("reason", UNSET)
        reason: WebhookServiceEventDataReason | Unset
        if isinstance(_reason,  Unset):
            reason = UNSET
        else:
            reason = check_webhook_service_event_data_reason(_reason)




        _source = d.pop("source", UNSET)
        source: WebhookServiceEventDataSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = check_webhook_service_event_data_source(_source)




        _effective_at = d.pop("effectiveAt", UNSET)
        effective_at: datetime.datetime | Unset
        if isinstance(_effective_at,  Unset):
            effective_at = UNSET
        else:
            effective_at = datetime.datetime.fromisoformat(_effective_at)




        def _parse_disconnect_kind(data: object) -> None | Unset | WebhookServiceEventDataDisconnectKindType1 | WebhookServiceEventDataDisconnectKindType2Type1 | WebhookServiceEventDataDisconnectKindType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_kind_type_1 = check_webhook_service_event_data_disconnect_kind_type_1(data)



                return disconnect_kind_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_kind_type_2_type_1 = check_webhook_service_event_data_disconnect_kind_type_2_type_1(data)



                return disconnect_kind_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnect_kind_type_3_type_1 = check_webhook_service_event_data_disconnect_kind_type_3_type_1(data)



                return disconnect_kind_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookServiceEventDataDisconnectKindType1 | WebhookServiceEventDataDisconnectKindType2Type1 | WebhookServiceEventDataDisconnectKindType3Type1, data)

        disconnect_kind = _parse_disconnect_kind(d.pop("disconnectKind", UNSET))


        def _parse_reversal_request_by(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reversal_request_by_type_0 = datetime.date.fromisoformat(data)



                return reversal_request_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        reversal_request_by = _parse_reversal_request_by(d.pop("reversalRequestBy", UNSET))


        webhook_service_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            trunk_id=trunk_id,
            service_number=service_number,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            status=status,
            previous_status=previous_status,
            reason=reason,
            source=source,
            effective_at=effective_at,
            disconnect_kind=disconnect_kind,
            reversal_request_by=reversal_request_by,
        )


        webhook_service_event_data.additional_properties = d
        return webhook_service_event_data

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
