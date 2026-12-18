from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.recording_delivery_target import RecordingDeliveryTarget





T = TypeVar("T", bound="SetRecordingDeliveryResponse201")



@_attrs_define
class SetRecordingDeliveryResponse201:
    """ 
        Attributes:
            result (RecordingDeliveryTarget): Where your call recordings are copied, and how the copies are going. Secrets
                are never returned. Example: {'kind': 's3', 'active': True, 'status': 'ok', 'lastError': None, 'deliverFrom':
                '2026-12-05T09:00:00+00:00', 'lastDeliveredAt': '2026-12-05T09:31:12+00:00', 'lastFailedAt': None,
                'failingSince': None, 's3': {'endpoint': 'https://s3.ap-southeast-2.wasabisys.com', 'region': 'ap-southeast-2',
                'bucket': 'acme-call-recordings', 'prefix': 'checknetworks', 'pathStyle': False}, 'updatedAt':
                '2026-12-05T09:00:00+00:00'}.
     """

    result: RecordingDeliveryTarget
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.recording_delivery_target import RecordingDeliveryTarget # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recording_delivery_target import RecordingDeliveryTarget # noqa: PLC0415
        d = dict(src_dict)
        result = RecordingDeliveryTarget.from_dict(d.pop("result"))




        set_recording_delivery_response_201 = cls(
            result=result,
        )


        set_recording_delivery_response_201.additional_properties = d
        return set_recording_delivery_response_201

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
