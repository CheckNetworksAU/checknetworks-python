from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.recording_delivery_target_kind import check_recording_delivery_target_kind
from ..models.recording_delivery_target_kind import RecordingDeliveryTargetKind
from ..models.recording_delivery_target_status import check_recording_delivery_target_status
from ..models.recording_delivery_target_status import RecordingDeliveryTargetStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.recording_delivery_target_s3 import RecordingDeliveryTargetS3
  from ..models.recording_delivery_target_sftp import RecordingDeliveryTargetSftp





T = TypeVar("T", bound="RecordingDeliveryTarget")



@_attrs_define
class RecordingDeliveryTarget:
    """ Where your call recordings are copied, and how the copies are going. Secrets are never returned.

        Example:
            {'kind': 's3', 'active': True, 'status': 'ok', 'lastError': None, 'deliverFrom': '2026-12-05T09:00:00+00:00',
                'lastDeliveredAt': '2026-12-05T09:31:12+00:00', 'lastFailedAt': None, 'failingSince': None, 's3': {'endpoint':
                'https://s3.ap-southeast-2.wasabisys.com', 'region': 'ap-southeast-2', 'bucket': 'acme-call-recordings',
                'prefix': 'checknetworks', 'pathStyle': False}, 'updatedAt': '2026-12-05T09:00:00+00:00'}

        Attributes:
            kind (RecordingDeliveryTargetKind):
            active (bool): Whether new recordings are copied.
            status (RecordingDeliveryTargetStatus): `new` until the first copy lands, `ok` while copies land, `failing` once
                one does not (it is tried again for about a day).
            last_error (None | str): Why the last copy failed, while `failing`.
            deliver_from (datetime.datetime): Recordings made from here on are copied.
            last_delivered_at (datetime.datetime | None):
            last_failed_at (datetime.datetime | None):
            failing_since (datetime.datetime | None): When the copies started failing, while `failing`.
            updated_at (datetime.datetime | None):
            s3 (RecordingDeliveryTargetS3 | Unset): Present when `kind` is `s3`.
            sftp (RecordingDeliveryTargetSftp | Unset): Present when `kind` is `sftp`.
     """

    kind: RecordingDeliveryTargetKind
    active: bool
    status: RecordingDeliveryTargetStatus
    last_error: None | str
    deliver_from: datetime.datetime
    last_delivered_at: datetime.datetime | None
    last_failed_at: datetime.datetime | None
    failing_since: datetime.datetime | None
    updated_at: datetime.datetime | None
    s3: RecordingDeliveryTargetS3 | Unset = UNSET
    sftp: RecordingDeliveryTargetSftp | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.recording_delivery_target_s3 import RecordingDeliveryTargetS3 # noqa: PLC0415
        from ..models.recording_delivery_target_sftp import RecordingDeliveryTargetSftp # noqa: PLC0415
        kind: str = self.kind

        active = self.active

        status: str = self.status

        last_error: None | str
        last_error = self.last_error

        deliver_from = self.deliver_from.isoformat()

        last_delivered_at: None | str
        if isinstance(self.last_delivered_at, datetime.datetime):
            last_delivered_at = self.last_delivered_at.isoformat()
        else:
            last_delivered_at = self.last_delivered_at

        last_failed_at: None | str
        if isinstance(self.last_failed_at, datetime.datetime):
            last_failed_at = self.last_failed_at.isoformat()
        else:
            last_failed_at = self.last_failed_at

        failing_since: None | str
        if isinstance(self.failing_since, datetime.datetime):
            failing_since = self.failing_since.isoformat()
        else:
            failing_since = self.failing_since

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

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
            "active": active,
            "status": status,
            "lastError": last_error,
            "deliverFrom": deliver_from,
            "lastDeliveredAt": last_delivered_at,
            "lastFailedAt": last_failed_at,
            "failingSince": failing_since,
            "updatedAt": updated_at,
        })
        if s3 is not UNSET:
            field_dict["s3"] = s3
        if sftp is not UNSET:
            field_dict["sftp"] = sftp

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recording_delivery_target_s3 import RecordingDeliveryTargetS3 # noqa: PLC0415
        from ..models.recording_delivery_target_sftp import RecordingDeliveryTargetSftp # noqa: PLC0415
        d = dict(src_dict)
        kind = check_recording_delivery_target_kind(d.pop("kind"))




        active = d.pop("active")

        status = check_recording_delivery_target_status(d.pop("status"))




        def _parse_last_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_error = _parse_last_error(d.pop("lastError"))


        deliver_from = datetime.datetime.fromisoformat(d.pop("deliverFrom"))




        def _parse_last_delivered_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_delivered_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_delivered_at = _parse_last_delivered_at(d.pop("lastDeliveredAt"))


        def _parse_last_failed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_failed_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_failed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_failed_at = _parse_last_failed_at(d.pop("lastFailedAt"))


        def _parse_failing_since(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failing_since_type_0 = datetime.datetime.fromisoformat(data)



                return failing_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        failing_since = _parse_failing_since(d.pop("failingSince"))


        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))


        _s3 = d.pop("s3", UNSET)
        s3: RecordingDeliveryTargetS3 | Unset
        if isinstance(_s3,  Unset):
            s3 = UNSET
        else:
            s3 = RecordingDeliveryTargetS3.from_dict(_s3)




        _sftp = d.pop("sftp", UNSET)
        sftp: RecordingDeliveryTargetSftp | Unset
        if isinstance(_sftp,  Unset):
            sftp = UNSET
        else:
            sftp = RecordingDeliveryTargetSftp.from_dict(_sftp)




        recording_delivery_target = cls(
            kind=kind,
            active=active,
            status=status,
            last_error=last_error,
            deliver_from=deliver_from,
            last_delivered_at=last_delivered_at,
            last_failed_at=last_failed_at,
            failing_since=failing_since,
            updated_at=updated_at,
            s3=s3,
            sftp=sftp,
        )


        recording_delivery_target.additional_properties = d
        return recording_delivery_target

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
