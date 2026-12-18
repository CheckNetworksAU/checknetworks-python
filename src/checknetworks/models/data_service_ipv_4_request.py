from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_ipv_4_request_action import check_data_service_ipv_4_request_action
from ..models.data_service_ipv_4_request_action import DataServiceIpv4RequestAction
from ..models.data_service_ipv_4_request_status import check_data_service_ipv_4_request_status
from ..models.data_service_ipv_4_request_status import DataServiceIpv4RequestStatus
from ..models.data_service_ipv_4_request_type import check_data_service_ipv_4_request_type
from ..models.data_service_ipv_4_request_type import DataServiceIpv4RequestType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="DataServiceIpv4Request")



@_attrs_define
class DataServiceIpv4Request:
    """ A request to change a service's IPv4 address that waits for us: a dynamic public address, which is free but we
    approve first, or a static address added to or removed from a service whose address the network gives, which we
    apply for you and can take up to one business day. Until it is done the service keeps its type, CGNAT for a new
    service.

        Attributes:
            type_ (DataServiceIpv4RequestType): The type asked for: `dynamic` for a dynamic public address, `static` for a
                static address where the network gives the address.
            status (DataServiceIpv4RequestStatus): `pending` waits for us. `approved` means it is done: the service has its
                dynamic public address, or its static address was added (in `ipAddress`) or removed. `declined` comes with our
                `reason`. `withdrawn` means you picked another type before we decided, or the service left our network. Example:
                pending.
            action (DataServiceIpv4RequestAction | Unset): `add`, or `remove` when a static address is taken off. A dynamic
                public ask is always `add`. Example: add.
            reason (None | str | Unset): Why we declined it. Null unless `declined`.
            ip_address (None | str | Unset): The static address the network gave, once a static add is `approved`. Null
                otherwise. Example: 203.0.113.25.
            requested_at (datetime.datetime | None | Unset):
            decided_at (datetime.datetime | None | Unset): When we approved or declined it, or it was withdrawn.
     """

    type_: DataServiceIpv4RequestType
    status: DataServiceIpv4RequestStatus
    action: DataServiceIpv4RequestAction | Unset = UNSET
    reason: None | str | Unset = UNSET
    ip_address: None | str | Unset = UNSET
    requested_at: datetime.datetime | None | Unset = UNSET
    decided_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        status: str = self.status

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action


        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        ip_address: None | str | Unset
        if isinstance(self.ip_address, Unset):
            ip_address = UNSET
        else:
            ip_address = self.ip_address

        requested_at: None | str | Unset
        if isinstance(self.requested_at, Unset):
            requested_at = UNSET
        elif isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        decided_at: None | str | Unset
        if isinstance(self.decided_at, Unset):
            decided_at = UNSET
        elif isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "status": status,
        })
        if action is not UNSET:
            field_dict["action"] = action
        if reason is not UNSET:
            field_dict["reason"] = reason
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_data_service_ipv_4_request_type(d.pop("type"))




        status = check_data_service_ipv_4_request_status(d.pop("status"))




        _action = d.pop("action", UNSET)
        action: DataServiceIpv4RequestAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = check_data_service_ipv_4_request_action(_action)




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_ip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_address = _parse_ip_address(d.pop("ipAddress", UNSET))


        def _parse_requested_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        requested_at = _parse_requested_at(d.pop("requestedAt", UNSET))


        def _parse_decided_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)



                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        decided_at = _parse_decided_at(d.pop("decidedAt", UNSET))


        data_service_ipv_4_request = cls(
            type_=type_,
            status=status,
            action=action,
            reason=reason,
            ip_address=ip_address,
            requested_at=requested_at,
            decided_at=decided_at,
        )


        data_service_ipv_4_request.additional_properties = d
        return data_service_ipv_4_request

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
