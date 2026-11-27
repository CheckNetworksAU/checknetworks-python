from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_verification_code_response_202_result_channel import check_create_end_user_verification_code_response_202_result_channel
from ..models.create_end_user_verification_code_response_202_result_channel import CreateEndUserVerificationCodeResponse202ResultChannel
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CreateEndUserVerificationCodeResponse202Result")



@_attrs_define
class CreateEndUserVerificationCodeResponse202Result:
    """ 
        Attributes:
            verification_id (UUID):
            channel (CreateEndUserVerificationCodeResponse202ResultChannel):
            destination (str): Where it went, masked, such as `*******001` or `j***@example.com`.
            expires_at (datetime.datetime):
     """

    verification_id: UUID
    channel: CreateEndUserVerificationCodeResponse202ResultChannel
    destination: str
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        verification_id = str(self.verification_id)

        channel: str = self.channel

        destination = self.destination

        expires_at = self.expires_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "verificationId": verification_id,
            "channel": channel,
            "destination": destination,
            "expiresAt": expires_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        verification_id = UUID(d.pop("verificationId"))




        channel = check_create_end_user_verification_code_response_202_result_channel(d.pop("channel"))




        destination = d.pop("destination")

        expires_at = datetime.datetime.fromisoformat(d.pop("expiresAt"))




        create_end_user_verification_code_response_202_result = cls(
            verification_id=verification_id,
            channel=channel,
            destination=destination,
            expires_at=expires_at,
        )


        create_end_user_verification_code_response_202_result.additional_properties = d
        return create_end_user_verification_code_response_202_result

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
