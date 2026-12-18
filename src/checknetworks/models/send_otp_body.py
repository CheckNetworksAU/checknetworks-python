from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.send_otp_body_channel import check_send_otp_body_channel
from ..models.send_otp_body_channel import SendOtpBodyChannel
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.send_otp_body_risk_context_type_0 import SendOtpBodyRiskContextType0





T = TypeVar("T", bound="SendOtpBody")



@_attrs_define
class SendOtpBody:
    """ 
        Attributes:
            channel (SendOtpBodyChannel): How the code goes out.
            phone_number (str): The number to send it to, with its country code. A leading `+`, spaces, brackets and dashes
                are ignored. 8 to 15 digits. Example: +61412345678.
            otp (str): The code itself, 4 to 10 digits. Example: 123456.
            nonce (str): Entra's unique value for this code. A repeat is not sent again. Example:
                6b1f0f3e-0c5c-4a43-9f7e-2a8a9d1c4e55.
            message (None | str | Unset): The SMS text, as Entra wrote it. It must hold `otp`. Required for `sms`. Ignored
                for `voice`, where we read the code out in `locale`. Example: Use verification code 123456 for Microsoft
                authentication..
            locale (None | str | Unset): The user's language, such as `en-AU`. Example: en-AU.
            tenant_id (None | str | Unset): The Entra tenant asking. When it is sent, it must be the integration's tenant,
                or the request is refused with `400` `tenant_mismatch`. Example: 3f9a1c2e-8b7d-4e6f-a5c4-1d2e3f4a5b6c.
            correlation_id (None | str | Unset): Entra's ID for the sign-in, kept with the request. Example:
                0f4b2d7e-9c13-4a8e-b6d5-7e2a1c9f3b80.
            ttl_seconds (int | None | Unset): How long the code lasts. A voice call not answered in this time is not placed.
                300 when it is not sent. Example: 300.
            risk_context (None | SendOtpBodyRiskContextType0 | Unset): What Entra knows of the sign-in, kept with the
                request.
     """

    channel: SendOtpBodyChannel
    phone_number: str
    otp: str
    nonce: str
    message: None | str | Unset = UNSET
    locale: None | str | Unset = UNSET
    tenant_id: None | str | Unset = UNSET
    correlation_id: None | str | Unset = UNSET
    ttl_seconds: int | None | Unset = UNSET
    risk_context: None | SendOtpBodyRiskContextType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.send_otp_body_risk_context_type_0 import SendOtpBodyRiskContextType0 # noqa: PLC0415
        channel: str = self.channel

        phone_number = self.phone_number

        otp = self.otp

        nonce = self.nonce

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        locale: None | str | Unset
        if isinstance(self.locale, Unset):
            locale = UNSET
        else:
            locale = self.locale

        tenant_id: None | str | Unset
        if isinstance(self.tenant_id, Unset):
            tenant_id = UNSET
        else:
            tenant_id = self.tenant_id

        correlation_id: None | str | Unset
        if isinstance(self.correlation_id, Unset):
            correlation_id = UNSET
        else:
            correlation_id = self.correlation_id

        ttl_seconds: int | None | Unset
        if isinstance(self.ttl_seconds, Unset):
            ttl_seconds = UNSET
        else:
            ttl_seconds = self.ttl_seconds

        risk_context: dict[str, Any] | None | Unset
        if isinstance(self.risk_context, Unset):
            risk_context = UNSET
        elif isinstance(self.risk_context, SendOtpBodyRiskContextType0):
            risk_context = self.risk_context.to_dict()
        else:
            risk_context = self.risk_context


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channel": channel,
            "phoneNumber": phone_number,
            "otp": otp,
            "nonce": nonce,
        })
        if message is not UNSET:
            field_dict["message"] = message
        if locale is not UNSET:
            field_dict["locale"] = locale
        if tenant_id is not UNSET:
            field_dict["tenantId"] = tenant_id
        if correlation_id is not UNSET:
            field_dict["correlationId"] = correlation_id
        if ttl_seconds is not UNSET:
            field_dict["ttlSeconds"] = ttl_seconds
        if risk_context is not UNSET:
            field_dict["riskContext"] = risk_context

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.send_otp_body_risk_context_type_0 import SendOtpBodyRiskContextType0 # noqa: PLC0415
        d = dict(src_dict)
        channel = check_send_otp_body_channel(d.pop("channel"))




        phone_number = d.pop("phoneNumber")

        otp = d.pop("otp")

        nonce = d.pop("nonce")

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))


        def _parse_locale(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locale = _parse_locale(d.pop("locale", UNSET))


        def _parse_tenant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tenant_id = _parse_tenant_id(d.pop("tenantId", UNSET))


        def _parse_correlation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        correlation_id = _parse_correlation_id(d.pop("correlationId", UNSET))


        def _parse_ttl_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ttl_seconds = _parse_ttl_seconds(d.pop("ttlSeconds", UNSET))


        def _parse_risk_context(data: object) -> None | SendOtpBodyRiskContextType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                risk_context_type_0 = SendOtpBodyRiskContextType0.from_dict(data)



                return risk_context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SendOtpBodyRiskContextType0 | Unset, data)

        risk_context = _parse_risk_context(d.pop("riskContext", UNSET))


        send_otp_body = cls(
            channel=channel,
            phone_number=phone_number,
            otp=otp,
            nonce=nonce,
            message=message,
            locale=locale,
            tenant_id=tenant_id,
            correlation_id=correlation_id,
            ttl_seconds=ttl_seconds,
            risk_context=risk_context,
        )


        send_otp_body.additional_properties = d
        return send_otp_body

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
