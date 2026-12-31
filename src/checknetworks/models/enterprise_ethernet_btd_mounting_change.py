from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.enterprise_ethernet_btd_mounting_change_mounting import check_enterprise_ethernet_btd_mounting_change_mounting
from ..models.enterprise_ethernet_btd_mounting_change_mounting import EnterpriseEthernetBtdMountingChangeMounting
from ..models.enterprise_ethernet_btd_mounting_change_status import check_enterprise_ethernet_btd_mounting_change_status
from ..models.enterprise_ethernet_btd_mounting_change_status import EnterpriseEthernetBtdMountingChangeStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EnterpriseEthernetBtdMountingChange")



@_attrs_define
class EnterpriseEthernetBtdMountingChange:
    """ A BTD mounting change asked for on an Enterprise Ethernet order. Our staff make it by hand: it is `Pending` until
    they have, then `Done`, or `Refused` with the reason. `order.btdMountingChanged` or `order.btdMountingChangeRefused`
    tells you the outcome.

        Attributes:
            id (UUID): The change's id, as `id` on its webhook.
            mounting (EnterpriseEthernetBtdMountingChangeMounting): The mounting asked for.
            device_version (str): The BTD device version asked for. Example: BTD-2.1.
            status (EnterpriseEthernetBtdMountingChangeStatus):
            reason (None | str): Why our staff refused it. Null unless `status` is `Refused`.
            requested_at (datetime.datetime | None):
            decided_at (datetime.datetime | None): When our staff recorded the outcome. Null while it is `Pending`.
     """

    id: UUID
    mounting: EnterpriseEthernetBtdMountingChangeMounting
    device_version: str
    status: EnterpriseEthernetBtdMountingChangeStatus
    reason: None | str
    requested_at: datetime.datetime | None
    decided_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        mounting: str = self.mounting

        device_version = self.device_version

        status: str = self.status

        reason: None | str
        reason = self.reason

        requested_at: None | str
        if isinstance(self.requested_at, datetime.datetime):
            requested_at = self.requested_at.isoformat()
        else:
            requested_at = self.requested_at

        decided_at: None | str
        if isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "mounting": mounting,
            "deviceVersion": device_version,
            "status": status,
            "reason": reason,
            "requestedAt": requested_at,
            "decidedAt": decided_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        mounting = check_enterprise_ethernet_btd_mounting_change_mounting(d.pop("mounting"))




        device_version = d.pop("deviceVersion")

        status = check_enterprise_ethernet_btd_mounting_change_status(d.pop("status"))




        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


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


        def _parse_decided_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)



                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        decided_at = _parse_decided_at(d.pop("decidedAt"))


        enterprise_ethernet_btd_mounting_change = cls(
            id=id,
            mounting=mounting,
            device_version=device_version,
            status=status,
            reason=reason,
            requested_at=requested_at,
            decided_at=decided_at,
        )


        enterprise_ethernet_btd_mounting_change.additional_properties = d
        return enterprise_ethernet_btd_mounting_change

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
