from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_suspension_suspended_by_type_1 import check_data_service_suspension_suspended_by_type_1
from ..models.data_service_suspension_suspended_by_type_1 import DataServiceSuspensionSuspendedByType1
from ..models.data_service_suspension_suspended_by_type_2_type_1 import check_data_service_suspension_suspended_by_type_2_type_1
from ..models.data_service_suspension_suspended_by_type_2_type_1 import DataServiceSuspensionSuspendedByType2Type1
from ..models.data_service_suspension_suspended_by_type_3_type_1 import check_data_service_suspension_suspended_by_type_3_type_1
from ..models.data_service_suspension_suspended_by_type_3_type_1 import DataServiceSuspensionSuspendedByType3Type1
from typing import cast
import datetime






T = TypeVar("T", bound="DataServiceSuspension")



@_attrs_define
class DataServiceSuspension:
    """ Whether you can suspend or resume the service, and the suspension on it now. You can suspend a service only where
    Check Networks runs its sign-in. On any other service `offered` is false and `notOfferedReason` says why.

        Attributes:
            offered (bool): Whether `POST /data/services/{ref}/suspend` would suspend the service now.
            not_offered_reason (None | str): Why a suspend is not offered, in words you can show your customer. Null when it
                is offered. Example: This service does not sign in through Check Networks, so it cannot be suspended. Disconnect
                it if it needs to stop..
            suspended (bool): Whether a suspension you or Check Networks placed is on the service. A service suspended only
                for an unpaid account reads false here, and its `status` is Suspended.
            suspended_by (DataServiceSuspensionSuspendedByType1 | DataServiceSuspensionSuspendedByType2Type1 |
                DataServiceSuspensionSuspendedByType3Type1 | None): Who placed the suspension. Only Check Networks can lift one
                it placed. Null when there is none.
            suspended_at (datetime.datetime | None):
            suspend_reason (None | str): The reason you gave. Null for a suspension Check Networks placed, and when there is
                none.
            can_resume (bool): Whether `POST /data/services/{ref}/resume` would lift the suspension now.
            takes_effect (str): How soon a suspend or a resume reaches the end user's connection. Example: within 15
                minutes.
     """

    offered: bool
    not_offered_reason: None | str
    suspended: bool
    suspended_by: DataServiceSuspensionSuspendedByType1 | DataServiceSuspensionSuspendedByType2Type1 | DataServiceSuspensionSuspendedByType3Type1 | None
    suspended_at: datetime.datetime | None
    suspend_reason: None | str
    can_resume: bool
    takes_effect: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        offered = self.offered

        not_offered_reason: None | str
        not_offered_reason = self.not_offered_reason

        suspended = self.suspended

        suspended_by: None | str
        if isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        elif isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        elif isinstance(self.suspended_by, str):
            suspended_by = self.suspended_by
        else:
            suspended_by = self.suspended_by

        suspended_at: None | str
        if isinstance(self.suspended_at, datetime.datetime):
            suspended_at = self.suspended_at.isoformat()
        else:
            suspended_at = self.suspended_at

        suspend_reason: None | str
        suspend_reason = self.suspend_reason

        can_resume = self.can_resume

        takes_effect = self.takes_effect


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "offered": offered,
            "notOfferedReason": not_offered_reason,
            "suspended": suspended,
            "suspendedBy": suspended_by,
            "suspendedAt": suspended_at,
            "suspendReason": suspend_reason,
            "canResume": can_resume,
            "takesEffect": takes_effect,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        offered = d.pop("offered")

        def _parse_not_offered_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        not_offered_reason = _parse_not_offered_reason(d.pop("notOfferedReason"))


        suspended = d.pop("suspended")

        def _parse_suspended_by(data: object) -> DataServiceSuspensionSuspendedByType1 | DataServiceSuspensionSuspendedByType2Type1 | DataServiceSuspensionSuspendedByType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_1 = check_data_service_suspension_suspended_by_type_1(data)



                return suspended_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_2_type_1 = check_data_service_suspension_suspended_by_type_2_type_1(data)



                return suspended_by_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_by_type_3_type_1 = check_data_service_suspension_suspended_by_type_3_type_1(data)



                return suspended_by_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceSuspensionSuspendedByType1 | DataServiceSuspensionSuspendedByType2Type1 | DataServiceSuspensionSuspendedByType3Type1 | None, data)

        suspended_by = _parse_suspended_by(d.pop("suspendedBy"))


        def _parse_suspended_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_at_type_0 = datetime.datetime.fromisoformat(data)



                return suspended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        suspended_at = _parse_suspended_at(d.pop("suspendedAt"))


        def _parse_suspend_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        suspend_reason = _parse_suspend_reason(d.pop("suspendReason"))


        can_resume = d.pop("canResume")

        takes_effect = d.pop("takesEffect")

        data_service_suspension = cls(
            offered=offered,
            not_offered_reason=not_offered_reason,
            suspended=suspended,
            suspended_by=suspended_by,
            suspended_at=suspended_at,
            suspend_reason=suspend_reason,
            can_resume=can_resume,
            takes_effect=takes_effect,
        )


        data_service_suspension.additional_properties = d
        return data_service_suspension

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
