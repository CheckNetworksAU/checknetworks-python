from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_verification_code_body_channel import check_create_end_user_verification_code_body_channel
from ..models.create_end_user_verification_code_body_channel import CreateEndUserVerificationCodeBodyChannel
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateEndUserVerificationCodeBody")



@_attrs_define
class CreateEndUserVerificationCodeBody:
    """ 
        Attributes:
            channel (CreateEndUserVerificationCodeBodyChannel):
            reason (str): Why the code is being sent, for the audit log.
            sms_from (None | str | Unset): The approved sender to send the SMS from, when you have more than one.
     """

    channel: CreateEndUserVerificationCodeBodyChannel
    reason: str
    sms_from: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        channel: str = self.channel

        reason = self.reason

        sms_from: None | str | Unset
        if isinstance(self.sms_from, Unset):
            sms_from = UNSET
        else:
            sms_from = self.sms_from


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channel": channel,
            "reason": reason,
        })
        if sms_from is not UNSET:
            field_dict["smsFrom"] = sms_from

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        channel = check_create_end_user_verification_code_body_channel(d.pop("channel"))




        reason = d.pop("reason")

        def _parse_sms_from(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sms_from = _parse_sms_from(d.pop("smsFrom", UNSET))


        create_end_user_verification_code_body = cls(
            channel=channel,
            reason=reason,
            sms_from=sms_from,
        )


        create_end_user_verification_code_body.additional_properties = d
        return create_end_user_verification_code_body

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
