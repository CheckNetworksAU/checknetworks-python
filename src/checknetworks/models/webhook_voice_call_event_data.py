from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_voice_call_event_data_direction import check_webhook_voice_call_event_data_direction
from ..models.webhook_voice_call_event_data_direction import WebhookVoiceCallEventDataDirection
from ..models.webhook_voice_call_event_data_service_type import check_webhook_voice_call_event_data_service_type
from ..models.webhook_voice_call_event_data_service_type import WebhookVoiceCallEventDataServiceType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookVoiceCallEventData")



@_attrs_define
class WebhookVoiceCallEventData:
    """ 
        Attributes:
            cgrid (str | Unset): The call record's id, as `cgrid` on `GET /voice/cdrs`.
            service_type (WebhookVoiceCallEventDataServiceType | Unset):
            service_id (None | str | Unset): The trunk's sipUsername, as `GET /trunks` and the trunk events name it. Null
                for a line with no SIP credential.
            tenant_handle (str | Unset): Deprecated. Use `serviceId`. The trunk or line's internal handle. We remove it in
                the next release.
            direction (WebhookVoiceCallEventDataDirection | Unset): `outbound` is a call your PBX placed to a carrier.
                `inbound` is a call a carrier delivered to your PBX.
            dialled_e164 (None | str | Unset):
            cli_e164 (None | str | Unset): The presented caller id.
            start_at (datetime.datetime | None | Unset):
            end_at (datetime.datetime | None | Unset):
            duration_seconds (int | Unset):
            disposition (str | Unset):
            cost_ex_gst (str | Unset): The rated charge without GST, as a dollar string. The same figure as `costExGst` on
                the CDR endpoints. Example: 0.25.
            cost_gst (str | Unset): The GST on the charge. Example: 0.03.
            cost_inc_gst (str | Unset): The charge with GST. `costExGst` plus `costGst`. Example: 0.28.
            currency (str | Unset):  Example: AUD.
            total_cents (int | Unset): Deprecated. Use `costExGst`. The rated charge in cents without GST. We send it for
                one more release and then remove it.
     """

    cgrid: str | Unset = UNSET
    service_type: WebhookVoiceCallEventDataServiceType | Unset = UNSET
    service_id: None | str | Unset = UNSET
    tenant_handle: str | Unset = UNSET
    direction: WebhookVoiceCallEventDataDirection | Unset = UNSET
    dialled_e164: None | str | Unset = UNSET
    cli_e164: None | str | Unset = UNSET
    start_at: datetime.datetime | None | Unset = UNSET
    end_at: datetime.datetime | None | Unset = UNSET
    duration_seconds: int | Unset = UNSET
    disposition: str | Unset = UNSET
    cost_ex_gst: str | Unset = UNSET
    cost_gst: str | Unset = UNSET
    cost_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    total_cents: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cgrid = self.cgrid

        service_type: str | Unset = UNSET
        if not isinstance(self.service_type, Unset):
            service_type = self.service_type


        service_id: None | str | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        tenant_handle = self.tenant_handle

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction


        dialled_e164: None | str | Unset
        if isinstance(self.dialled_e164, Unset):
            dialled_e164 = UNSET
        else:
            dialled_e164 = self.dialled_e164

        cli_e164: None | str | Unset
        if isinstance(self.cli_e164, Unset):
            cli_e164 = UNSET
        else:
            cli_e164 = self.cli_e164

        start_at: None | str | Unset
        if isinstance(self.start_at, Unset):
            start_at = UNSET
        elif isinstance(self.start_at, datetime.datetime):
            start_at = self.start_at.isoformat()
        else:
            start_at = self.start_at

        end_at: None | str | Unset
        if isinstance(self.end_at, Unset):
            end_at = UNSET
        elif isinstance(self.end_at, datetime.datetime):
            end_at = self.end_at.isoformat()
        else:
            end_at = self.end_at

        duration_seconds = self.duration_seconds

        disposition = self.disposition

        cost_ex_gst = self.cost_ex_gst

        cost_gst = self.cost_gst

        cost_inc_gst = self.cost_inc_gst

        currency = self.currency

        total_cents = self.total_cents


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if cgrid is not UNSET:
            field_dict["cgrid"] = cgrid
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if tenant_handle is not UNSET:
            field_dict["tenantHandle"] = tenant_handle
        if direction is not UNSET:
            field_dict["direction"] = direction
        if dialled_e164 is not UNSET:
            field_dict["dialledE164"] = dialled_e164
        if cli_e164 is not UNSET:
            field_dict["cliE164"] = cli_e164
        if start_at is not UNSET:
            field_dict["startAt"] = start_at
        if end_at is not UNSET:
            field_dict["endAt"] = end_at
        if duration_seconds is not UNSET:
            field_dict["durationSeconds"] = duration_seconds
        if disposition is not UNSET:
            field_dict["disposition"] = disposition
        if cost_ex_gst is not UNSET:
            field_dict["costExGst"] = cost_ex_gst
        if cost_gst is not UNSET:
            field_dict["costGst"] = cost_gst
        if cost_inc_gst is not UNSET:
            field_dict["costIncGst"] = cost_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if total_cents is not UNSET:
            field_dict["totalCents"] = total_cents

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cgrid = d.pop("cgrid", UNSET)

        _service_type = d.pop("serviceType", UNSET)
        service_type: WebhookVoiceCallEventDataServiceType | Unset
        if isinstance(_service_type,  Unset):
            service_type = UNSET
        else:
            service_type = check_webhook_voice_call_event_data_service_type(_service_type)




        def _parse_service_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_id = _parse_service_id(d.pop("serviceId", UNSET))


        tenant_handle = d.pop("tenantHandle", UNSET)

        _direction = d.pop("direction", UNSET)
        direction: WebhookVoiceCallEventDataDirection | Unset
        if isinstance(_direction,  Unset):
            direction = UNSET
        else:
            direction = check_webhook_voice_call_event_data_direction(_direction)




        def _parse_dialled_e164(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dialled_e164 = _parse_dialled_e164(d.pop("dialledE164", UNSET))


        def _parse_cli_e164(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cli_e164 = _parse_cli_e164(d.pop("cliE164", UNSET))


        def _parse_start_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_at_type_0 = datetime.datetime.fromisoformat(data)



                return start_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_at = _parse_start_at(d.pop("startAt", UNSET))


        def _parse_end_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_at_type_0 = datetime.datetime.fromisoformat(data)



                return end_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        end_at = _parse_end_at(d.pop("endAt", UNSET))


        duration_seconds = d.pop("durationSeconds", UNSET)

        disposition = d.pop("disposition", UNSET)

        cost_ex_gst = d.pop("costExGst", UNSET)

        cost_gst = d.pop("costGst", UNSET)

        cost_inc_gst = d.pop("costIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        total_cents = d.pop("totalCents", UNSET)

        webhook_voice_call_event_data = cls(
            cgrid=cgrid,
            service_type=service_type,
            service_id=service_id,
            tenant_handle=tenant_handle,
            direction=direction,
            dialled_e164=dialled_e164,
            cli_e164=cli_e164,
            start_at=start_at,
            end_at=end_at,
            duration_seconds=duration_seconds,
            disposition=disposition,
            cost_ex_gst=cost_ex_gst,
            cost_gst=cost_gst,
            cost_inc_gst=cost_inc_gst,
            currency=currency,
            total_cents=total_cents,
        )


        webhook_voice_call_event_data.additional_properties = d
        return webhook_voice_call_event_data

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
