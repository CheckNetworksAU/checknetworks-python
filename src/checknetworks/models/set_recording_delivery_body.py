from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_recording_delivery_body_kind import check_set_recording_delivery_body_kind
from ..models.set_recording_delivery_body_kind import SetRecordingDeliveryBodyKind
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.set_recording_delivery_body_s3 import SetRecordingDeliveryBodyS3
  from ..models.set_recording_delivery_body_sftp import SetRecordingDeliveryBodySftp





T = TypeVar("T", bound="SetRecordingDeliveryBody")



@_attrs_define
class SetRecordingDeliveryBody:
    """ 
        Attributes:
            kind (SetRecordingDeliveryBodyKind):
            active (bool | Unset): Copy new recordings (default `true`); `false` pauses.
            s3 (SetRecordingDeliveryBodyS3 | Unset): Required when `kind` is `s3`.
            sftp (SetRecordingDeliveryBodySftp | Unset): Required when `kind` is `sftp`.
     """

    kind: SetRecordingDeliveryBodyKind
    active: bool | Unset = UNSET
    s3: SetRecordingDeliveryBodyS3 | Unset = UNSET
    sftp: SetRecordingDeliveryBodySftp | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.set_recording_delivery_body_s3 import SetRecordingDeliveryBodyS3 # noqa: PLC0415
        from ..models.set_recording_delivery_body_sftp import SetRecordingDeliveryBodySftp # noqa: PLC0415
        kind: str = self.kind

        active = self.active

        s3: dict[str, Any] | Unset = UNSET
        if not isinstance(self.s3, Unset):
            s3 = self.s3.to_dict()

        sftp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sftp, Unset):
            sftp = self.sftp.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
        })
        if active is not UNSET:
            field_dict["active"] = active
        if s3 is not UNSET:
            field_dict["s3"] = s3
        if sftp is not UNSET:
            field_dict["sftp"] = sftp

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.set_recording_delivery_body_s3 import SetRecordingDeliveryBodyS3 # noqa: PLC0415
        from ..models.set_recording_delivery_body_sftp import SetRecordingDeliveryBodySftp # noqa: PLC0415
        d = dict(src_dict)
        kind = check_set_recording_delivery_body_kind(d.pop("kind"))




        active = d.pop("active", UNSET)

        _s3 = d.pop("s3", UNSET)
        s3: SetRecordingDeliveryBodyS3 | Unset
        if isinstance(_s3,  Unset):
            s3 = UNSET
        else:
            s3 = SetRecordingDeliveryBodyS3.from_dict(_s3)




        _sftp = d.pop("sftp", UNSET)
        sftp: SetRecordingDeliveryBodySftp | Unset
        if isinstance(_sftp,  Unset):
            sftp = UNSET
        else:
            sftp = SetRecordingDeliveryBodySftp.from_dict(_sftp)




        set_recording_delivery_body = cls(
            kind=kind,
            active=active,
            s3=s3,
            sftp=sftp,
        )


        set_recording_delivery_body.additional_properties = d
        return set_recording_delivery_body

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
