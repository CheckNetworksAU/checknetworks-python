from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_filter_rebuild_status_type_1 import check_transit_filter_rebuild_status_type_1
from ..models.transit_filter_rebuild_status_type_1 import TransitFilterRebuildStatusType1
from ..models.transit_filter_rebuild_status_type_2_type_1 import check_transit_filter_rebuild_status_type_2_type_1
from ..models.transit_filter_rebuild_status_type_2_type_1 import TransitFilterRebuildStatusType2Type1
from ..models.transit_filter_rebuild_status_type_3_type_1 import check_transit_filter_rebuild_status_type_3_type_1
from ..models.transit_filter_rebuild_status_type_3_type_1 import TransitFilterRebuildStatusType3Type1
from typing import cast
import datetime






T = TypeVar("T", bound="TransitFilterRebuild")



@_attrs_define
class TransitFilterRebuild:
    """ The last time the route filter of a BGP IP transit service was asked to be rebuilt, and how it went.

        Attributes:
            service_number (str):  Example: IPT612021859279.
            requested_at (datetime.datetime | None): When the rebuild was asked for, or null when it never has been.
            next_allowed_at (datetime.datetime | None): When a rebuild can next be asked for, 15 minutes after the last;
                null when it never has been.
            status (None | TransitFilterRebuildStatusType1 | TransitFilterRebuildStatusType2Type1 |
                TransitFilterRebuildStatusType3Type1): `pending` while the rebuild runs, `applied` once our border holds the
                rebuilt filter, `failed` when it did not finish (our team is told; ask support if it does not clear), or null
                when no rebuild was asked for.
     """

    service_number: str
    requested_at: datetime.datetime | None
    next_allowed_at: datetime.datetime | None
    status: None | TransitFilterRebuildStatusType1 | TransitFilterRebuildStatusType2Type1 | TransitFilterRebuildStatusType3Type1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_number = self.service_number

        requested_at: None | str
        if isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        next_allowed_at: None | str
        if isinstance(self.next_allowed_at, datetime.datetime):
            next_allowed_at = self.next_allowed_at.isoformat()
        else:
            next_allowed_at = self.next_allowed_at

        status: None | str
        if isinstance(self.status, str):
            status = self.status
        elif isinstance(self.status, str):
            status = self.status
        elif isinstance(self.status, str):
            status = self.status
        else:
            status = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceNumber": service_number,
            "requestedAt": requested_at,
            "nextAllowedAt": next_allowed_at,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_number = d.pop("serviceNumber")

        def _parse_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        requested_at = _parse_requested_at(d.pop("requestedAt"))


        def _parse_next_allowed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_allowed_at_type_0 = datetime.datetime.fromisoformat(data)



                return next_allowed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        next_allowed_at = _parse_next_allowed_at(d.pop("nextAllowedAt"))


        def _parse_status(data: object) -> None | TransitFilterRebuildStatusType1 | TransitFilterRebuildStatusType2Type1 | TransitFilterRebuildStatusType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = check_transit_filter_rebuild_status_type_1(data)



                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_2_type_1 = check_transit_filter_rebuild_status_type_2_type_1(data)



                return status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_3_type_1 = check_transit_filter_rebuild_status_type_3_type_1(data)



                return status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitFilterRebuildStatusType1 | TransitFilterRebuildStatusType2Type1 | TransitFilterRebuildStatusType3Type1, data)

        status = _parse_status(d.pop("status"))


        transit_filter_rebuild = cls(
            service_number=service_number,
            requested_at=requested_at,
            next_allowed_at=next_allowed_at,
            status=status,
        )


        transit_filter_rebuild.additional_properties = d
        return transit_filter_rebuild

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
