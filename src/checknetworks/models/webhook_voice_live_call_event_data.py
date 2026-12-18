from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_voice_live_call_event_data_direction import check_webhook_voice_live_call_event_data_direction
from ..models.webhook_voice_live_call_event_data_direction import WebhookVoiceLiveCallEventDataDirection
from ..models.webhook_voice_live_call_event_data_service_type import check_webhook_voice_live_call_event_data_service_type
from ..models.webhook_voice_live_call_event_data_service_type import WebhookVoiceLiveCallEventDataServiceType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookVoiceLiveCallEventData")



@_attrs_define
class WebhookVoiceLiveCallEventData:
    """ 
        Attributes:
            cgrid (str): The call's id, as `cgrid` on `voice.call.completed` and `GET /voice/cdrs`.
            service_type (WebhookVoiceLiveCallEventDataServiceType):
            service_id (None | str): The trunk's sipUsername, as `GET /trunks` and the trunk events name it. Null for a line
                with no SIP credential.
            direction (WebhookVoiceLiveCallEventDataDirection): `outbound` is a call your PBX placed to a carrier. `inbound`
                is a call a carrier delivered to your PBX.
            dialled_e164 (None | str): The number called.
            cli_e164 (None | str): The presented caller id, as the call was set up.
            start_at (datetime.datetime | None): When the call was set up.
            answered_at (datetime.datetime | None): When it was answered. Null until `voice.call.answered`.
            tenant_handle (str | Unset): Deprecated. Use `serviceId`. The trunk or line's internal handle.
     """

    cgrid: str
    service_type: WebhookVoiceLiveCallEventDataServiceType
    service_id: None | str
    direction: WebhookVoiceLiveCallEventDataDirection
    dialled_e164: None | str
    cli_e164: None | str
    start_at: datetime.datetime | None
    answered_at: datetime.datetime | None
    tenant_handle: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cgrid = self.cgrid

        service_type: str = self.service_type

        service_id: None | str
        service_id = self.service_id

        direction: str = self.direction

        dialled_e164: None | str
        dialled_e164 = self.dialled_e164

        cli_e164: None | str
        cli_e164 = self.cli_e164

        start_at: None | str
        if isinstance(self.start_at, datetime.datetime):
            start_at = self.start_at.isoformat()
        else:
            start_at = self.start_at

        answered_at: None | str
        if isinstance(self.answered_at, datetime.datetime):
            answered_at = self.answered_at.isoformat()
        else:
            answered_at = self.answered_at

        tenant_handle = self.tenant_handle


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "cgrid": cgrid,
            "serviceType": service_type,
            "serviceId": service_id,
            "direction": direction,
            "dialledE164": dialled_e164,
            "cliE164": cli_e164,
            "startAt": start_at,
            "answeredAt": answered_at,
        })
        if tenant_handle is not UNSET:
            field_dict["tenantHandle"] = tenant_handle

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cgrid = d.pop("cgrid")

        service_type = check_webhook_voice_live_call_event_data_service_type(d.pop("serviceType"))




        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        direction = check_webhook_voice_live_call_event_data_direction(d.pop("direction"))




        def _parse_dialled_e164(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dialled_e164 = _parse_dialled_e164(d.pop("dialledE164"))


        def _parse_cli_e164(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cli_e164 = _parse_cli_e164(d.pop("cliE164"))


        def _parse_start_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_at_type_0 = datetime.datetime.fromisoformat(data)



                return start_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        start_at = _parse_start_at(d.pop("startAt"))


        def _parse_answered_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                answered_at_type_0 = datetime.datetime.fromisoformat(data)



                return answered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        answered_at = _parse_answered_at(d.pop("answeredAt"))


        tenant_handle = d.pop("tenantHandle", UNSET)

        webhook_voice_live_call_event_data = cls(
            cgrid=cgrid,
            service_type=service_type,
            service_id=service_id,
            direction=direction,
            dialled_e164=dialled_e164,
            cli_e164=cli_e164,
            start_at=start_at,
            answered_at=answered_at,
            tenant_handle=tenant_handle,
        )


        webhook_voice_live_call_event_data.additional_properties = d
        return webhook_voice_live_call_event_data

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
