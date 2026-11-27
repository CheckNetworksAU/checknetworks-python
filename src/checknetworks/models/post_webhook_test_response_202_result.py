from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="PostWebhookTestResponse202Result")



@_attrs_define
class PostWebhookTestResponse202Result:
    """ 
        Attributes:
            event_id (UUID):
            status (str):  Example: queued.
            event_type (str | Unset):  Example: ping.
     """

    event_id: UUID
    status: str
    event_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        event_id = str(self.event_id)

        status = self.status

        event_type = self.event_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "eventId": event_id,
            "status": status,
        })
        if event_type is not UNSET:
            field_dict["eventType"] = event_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        event_id = UUID(d.pop("eventId"))




        status = d.pop("status")

        event_type = d.pop("eventType", UNSET)

        post_webhook_test_response_202_result = cls(
            event_id=event_id,
            status=status,
            event_type=event_type,
        )


        post_webhook_test_response_202_result.additional_properties = d
        return post_webhook_test_response_202_result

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
