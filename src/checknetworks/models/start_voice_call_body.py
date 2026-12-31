from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="StartVoiceCallBody")



@_attrs_define
class StartVoiceCallBody:
    """ 
        Attributes:
            application_id (UUID): The application that will hold the call.
            to (str): The number to call, in E.164. It may include `+` and spaces.
            from_ (str): The caller ID to show. It must be a live number on your own account. A number approved through
                `POST /caller-id-authorisations` is not accepted here.
            ring_seconds (int | Unset): How long to let it ring. Default: 60.
            alongside_call_id (str | Unset): A live call of yours to place this one beside, so the two can be bridged.
     """

    application_id: UUID
    to: str
    from_: str
    ring_seconds: int | Unset = 60
    alongside_call_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        application_id = str(self.application_id)

        to = self.to

        from_ = self.from_

        ring_seconds = self.ring_seconds

        alongside_call_id = self.alongside_call_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "applicationId": application_id,
            "to": to,
            "from": from_,
        })
        if ring_seconds is not UNSET:
            field_dict["ringSeconds"] = ring_seconds
        if alongside_call_id is not UNSET:
            field_dict["alongsideCallId"] = alongside_call_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        application_id = UUID(d.pop("applicationId"))




        to = d.pop("to")

        from_ = d.pop("from")

        ring_seconds = d.pop("ringSeconds", UNSET)

        alongside_call_id = d.pop("alongsideCallId", UNSET)

        start_voice_call_body = cls(
            application_id=application_id,
            to=to,
            from_=from_,
            ring_seconds=ring_seconds,
            alongside_call_id=alongside_call_id,
        )


        start_voice_call_body.additional_properties = d
        return start_voice_call_body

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
