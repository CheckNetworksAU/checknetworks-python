from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_voicemail_event_data_service_type import check_webhook_voicemail_event_data_service_type
from ..models.webhook_voicemail_event_data_service_type import WebhookVoicemailEventDataServiceType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookVoicemailEventData")



@_attrs_define
class WebhookVoicemailEventData:
    """ 
        Attributes:
            service_type (WebhookVoicemailEventDataServiceType | Unset):
            service_id (None | str | Unset): The trunk's sipUsername, as `GET /trunks` and the trunk events name it. Null
                for a line with no SIP credential. For a message left in a Voicemail route's box, the number the call came in
                on, in E.164 without the plus (as the number events name it). Each message records its own number, so when
                several numbers share the box each message names the one that was called.
            tenant_handle (str | Unset): Deprecated. Use `serviceId`. The voice tenancy's internal handle. Absent for a
                Voicemail route's box, which has no voice tenancy. We remove it in the next release.
            mailbox (str | Unset): The mailbox number, or a Voicemail route's box name.
            caller_id_number (None | str | Unset):
            caller_id_name (None | str | Unset):
            duration_seconds (int | Unset):
            received_at (datetime.datetime | None | Unset):
     """

    service_type: WebhookVoicemailEventDataServiceType | Unset = UNSET
    service_id: None | str | Unset = UNSET
    tenant_handle: str | Unset = UNSET
    mailbox: str | Unset = UNSET
    caller_id_number: None | str | Unset = UNSET
    caller_id_name: None | str | Unset = UNSET
    duration_seconds: int | Unset = UNSET
    received_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_type: str | Unset = UNSET
        if not isinstance(self.service_type, Unset):
            service_type = self.service_type


        service_id: None | str | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        tenant_handle = self.tenant_handle

        mailbox = self.mailbox

        caller_id_number: None | str | Unset
        if isinstance(self.caller_id_number, Unset):
            caller_id_number = UNSET
        else:
            caller_id_number = self.caller_id_number

        caller_id_name: None | str | Unset
        if isinstance(self.caller_id_name, Unset):
            caller_id_name = UNSET
        else:
            caller_id_name = self.caller_id_name

        duration_seconds = self.duration_seconds

        received_at: None | str | Unset
        if isinstance(self.received_at, Unset):
            received_at = UNSET
        elif isinstance(self.received_at, datetime.datetime):
            received_at = self.received_at.isoformat()
        else:
            received_at = self.received_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if tenant_handle is not UNSET:
            field_dict["tenantHandle"] = tenant_handle
        if mailbox is not UNSET:
            field_dict["mailbox"] = mailbox
        if caller_id_number is not UNSET:
            field_dict["callerIdNumber"] = caller_id_number
        if caller_id_name is not UNSET:
            field_dict["callerIdName"] = caller_id_name
        if duration_seconds is not UNSET:
            field_dict["durationSeconds"] = duration_seconds
        if received_at is not UNSET:
            field_dict["receivedAt"] = received_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _service_type = d.pop("serviceType", UNSET)
        service_type: WebhookVoicemailEventDataServiceType | Unset
        if isinstance(_service_type,  Unset):
            service_type = UNSET
        else:
            service_type = check_webhook_voicemail_event_data_service_type(_service_type)




        def _parse_service_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_id = _parse_service_id(d.pop("serviceId", UNSET))


        tenant_handle = d.pop("tenantHandle", UNSET)

        mailbox = d.pop("mailbox", UNSET)

        def _parse_caller_id_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caller_id_number = _parse_caller_id_number(d.pop("callerIdNumber", UNSET))


        def _parse_caller_id_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        caller_id_name = _parse_caller_id_name(d.pop("callerIdName", UNSET))


        duration_seconds = d.pop("durationSeconds", UNSET)

        def _parse_received_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                received_at_type_0 = datetime.datetime.fromisoformat(data)



                return received_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        received_at = _parse_received_at(d.pop("receivedAt", UNSET))


        webhook_voicemail_event_data = cls(
            service_type=service_type,
            service_id=service_id,
            tenant_handle=tenant_handle,
            mailbox=mailbox,
            caller_id_number=caller_id_number,
            caller_id_name=caller_id_name,
            duration_seconds=duration_seconds,
            received_at=received_at,
        )


        webhook_voicemail_event_data.additional_properties = d
        return webhook_voicemail_event_data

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
