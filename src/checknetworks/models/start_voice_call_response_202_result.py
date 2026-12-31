from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.start_voice_call_response_202_result_status import check_start_voice_call_response_202_result_status
from ..models.start_voice_call_response_202_result_status import StartVoiceCallResponse202ResultStatus
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="StartVoiceCallResponse202Result")



@_attrs_define
class StartVoiceCallResponse202Result:
    """ 
        Attributes:
            call_id (str): The call's id. Its commands take it, and its events carry it.
            application_id (UUID):
            from_ (str): E.164 digits, with no leading `+`.
            to (str): E.164 digits, with no leading `+`.
            status (StartVoiceCallResponse202ResultStatus):
     """

    call_id: str
    application_id: UUID
    from_: str
    to: str
    status: StartVoiceCallResponse202ResultStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        call_id = self.call_id

        application_id = str(self.application_id)

        from_ = self.from_

        to = self.to

        status: str = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "callId": call_id,
            "applicationId": application_id,
            "from": from_,
            "to": to,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        call_id = d.pop("callId")

        application_id = UUID(d.pop("applicationId"))




        from_ = d.pop("from")

        to = d.pop("to")

        status = check_start_voice_call_response_202_result_status(d.pop("status"))




        start_voice_call_response_202_result = cls(
            call_id=call_id,
            application_id=application_id,
            from_=from_,
            to=to,
            status=status,
        )


        start_voice_call_response_202_result.additional_properties = d
        return start_voice_call_response_202_result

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
