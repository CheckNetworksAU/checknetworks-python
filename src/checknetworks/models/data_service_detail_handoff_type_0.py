from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_detail_handoff_type_0_outer_vlan_mode_type_1 import check_data_service_detail_handoff_type_0_outer_vlan_mode_type_1
from ..models.data_service_detail_handoff_type_0_outer_vlan_mode_type_1 import DataServiceDetailHandoffType0OuterVlanModeType1
from ..models.data_service_detail_handoff_type_0_outer_vlan_mode_type_2_type_1 import check_data_service_detail_handoff_type_0_outer_vlan_mode_type_2_type_1
from ..models.data_service_detail_handoff_type_0_outer_vlan_mode_type_2_type_1 import DataServiceDetailHandoffType0OuterVlanModeType2Type1
from ..models.data_service_detail_handoff_type_0_outer_vlan_mode_type_3_type_1 import check_data_service_detail_handoff_type_0_outer_vlan_mode_type_3_type_1
from ..models.data_service_detail_handoff_type_0_outer_vlan_mode_type_3_type_1 import DataServiceDetailHandoffType0OuterVlanModeType3Type1
from ..models.data_service_detail_handoff_type_0_path_status import check_data_service_detail_handoff_type_0_path_status
from ..models.data_service_detail_handoff_type_0_path_status import DataServiceDetailHandoffType0PathStatus
from ..models.data_service_detail_handoff_type_0_port_state_type_1 import check_data_service_detail_handoff_type_0_port_state_type_1
from ..models.data_service_detail_handoff_type_0_port_state_type_1 import DataServiceDetailHandoffType0PortStateType1
from ..models.data_service_detail_handoff_type_0_port_state_type_2_type_1 import check_data_service_detail_handoff_type_0_port_state_type_2_type_1
from ..models.data_service_detail_handoff_type_0_port_state_type_2_type_1 import DataServiceDetailHandoffType0PortStateType2Type1
from ..models.data_service_detail_handoff_type_0_port_state_type_3_type_1 import check_data_service_detail_handoff_type_0_port_state_type_3_type_1
from ..models.data_service_detail_handoff_type_0_port_state_type_3_type_1 import DataServiceDetailHandoffType0PortStateType3Type1
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="DataServiceDetailHandoffType0")



@_attrs_define
class DataServiceDetailHandoffType0:
    """ Where the service is handed to you at layer 2, as the portal's Customer-Side Handoff card shows it: the interconnect
    and its port, the tags, the path's status and when billing starts. Null unless the service is handed off on one of
    your interconnects.

        Attributes:
            interconnect_id (None | UUID): The interconnect, as `GET /data/interconnects` names it.
            port_state (DataServiceDetailHandoffType0PortStateType1 | DataServiceDetailHandoffType0PortStateType2Type1 |
                DataServiceDetailHandoffType0PortStateType3Type1 | None): The interconnect port's own state, read from our
                switch every minute.
            outer_vlan_mode (DataServiceDetailHandoffType0OuterVlanModeType1 |
                DataServiceDetailHandoffType0OuterVlanModeType2Type1 | DataServiceDetailHandoffType0OuterVlanModeType3Type1 |
                None): The interconnect's mode. `single`: one tag per service. `per_poi`: a tag per POI outside the service's
                tag.
            s_tag (int | None): Our own tag for your port on our side. You never see it on your port. Example: 3001.
            outer_vlan (int | None): The outer tag on your port: on a `per_poi` interconnect, the POI's tag. Example: 2001.
            inner_vlan (int | None): The service's own tag on your port. Example: 300.
            path_status (DataServiceDetailHandoffType0PathStatus): `waitingForPath`: we are building its path to your
                interconnect. `waitingForWholesaler`: the path is in place and no device has been seen on it yet; connect your
                equipment. `live`: a device has been seen on your side in the last 15 minutes. `noDeviceSeen`: none for 15
                minutes, since `lastSeenAt`. `cut`: the service is suspended and its path is cut until it resumes. `pathFailed`:
                we could not apply its path; it is tried again every 15 minutes.
            path_applied_at (datetime.datetime | None): When its path was applied; null until then.
            billing_starts_on (datetime.date | None): The day billing starts, or started: the day a device is first seen on
                it, or 10 business days after the path was applied, whichever is first. Null until the path is applied. Example:
                2026-12-14.
            billing_started (bool): True once the service is billing.
            last_seen_at (datetime.datetime | None): When a device was last seen on your side of the service.
     """

    interconnect_id: None | UUID
    port_state: DataServiceDetailHandoffType0PortStateType1 | DataServiceDetailHandoffType0PortStateType2Type1 | DataServiceDetailHandoffType0PortStateType3Type1 | None
    outer_vlan_mode: DataServiceDetailHandoffType0OuterVlanModeType1 | DataServiceDetailHandoffType0OuterVlanModeType2Type1 | DataServiceDetailHandoffType0OuterVlanModeType3Type1 | None
    s_tag: int | None
    outer_vlan: int | None
    inner_vlan: int | None
    path_status: DataServiceDetailHandoffType0PathStatus
    path_applied_at: datetime.datetime | None
    billing_starts_on: datetime.date | None
    billing_started: bool
    last_seen_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        interconnect_id: None | str
        if isinstance(self.interconnect_id, UUID):
            interconnect_id = str(self.interconnect_id)
        else:
            interconnect_id = self.interconnect_id

        port_state: None | str
        if isinstance(self.port_state, str):
            port_state = self.port_state
        elif isinstance(self.port_state, str):
            port_state = self.port_state
        elif isinstance(self.port_state, str):
            port_state = self.port_state
        else:
            port_state = self.port_state

        outer_vlan_mode: None | str
        if isinstance(self.outer_vlan_mode, str):
            outer_vlan_mode = self.outer_vlan_mode
        elif isinstance(self.outer_vlan_mode, str):
            outer_vlan_mode = self.outer_vlan_mode
        elif isinstance(self.outer_vlan_mode, str):
            outer_vlan_mode = self.outer_vlan_mode
        else:
            outer_vlan_mode = self.outer_vlan_mode

        s_tag: int | None
        s_tag = self.s_tag

        outer_vlan: int | None
        outer_vlan = self.outer_vlan

        inner_vlan: int | None
        inner_vlan = self.inner_vlan

        path_status: str = self.path_status

        path_applied_at: None | str
        if isinstance(self.path_applied_at, datetime.datetime):
            path_applied_at = self.path_applied_at.isoformat()
        else:
            path_applied_at = self.path_applied_at

        billing_starts_on: None | str
        if isinstance(self.billing_starts_on, datetime.date):
            billing_starts_on = self.billing_starts_on.isoformat()
        else:
            billing_starts_on = self.billing_starts_on

        billing_started = self.billing_started

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = self.last_seen_at.isoformat()
        else:
            last_seen_at = self.last_seen_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "interconnectId": interconnect_id,
            "portState": port_state,
            "outerVlanMode": outer_vlan_mode,
            "sTag": s_tag,
            "outerVlan": outer_vlan,
            "innerVlan": inner_vlan,
            "pathStatus": path_status,
            "pathAppliedAt": path_applied_at,
            "billingStartsOn": billing_starts_on,
            "billingStarted": billing_started,
            "lastSeenAt": last_seen_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_interconnect_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                interconnect_id_type_0 = UUID(data)



                return interconnect_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        interconnect_id = _parse_interconnect_id(d.pop("interconnectId"))


        def _parse_port_state(data: object) -> DataServiceDetailHandoffType0PortStateType1 | DataServiceDetailHandoffType0PortStateType2Type1 | DataServiceDetailHandoffType0PortStateType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                port_state_type_1 = check_data_service_detail_handoff_type_0_port_state_type_1(data)



                return port_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                port_state_type_2_type_1 = check_data_service_detail_handoff_type_0_port_state_type_2_type_1(data)



                return port_state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                port_state_type_3_type_1 = check_data_service_detail_handoff_type_0_port_state_type_3_type_1(data)



                return port_state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceDetailHandoffType0PortStateType1 | DataServiceDetailHandoffType0PortStateType2Type1 | DataServiceDetailHandoffType0PortStateType3Type1 | None, data)

        port_state = _parse_port_state(d.pop("portState"))


        def _parse_outer_vlan_mode(data: object) -> DataServiceDetailHandoffType0OuterVlanModeType1 | DataServiceDetailHandoffType0OuterVlanModeType2Type1 | DataServiceDetailHandoffType0OuterVlanModeType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outer_vlan_mode_type_1 = check_data_service_detail_handoff_type_0_outer_vlan_mode_type_1(data)



                return outer_vlan_mode_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outer_vlan_mode_type_2_type_1 = check_data_service_detail_handoff_type_0_outer_vlan_mode_type_2_type_1(data)



                return outer_vlan_mode_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outer_vlan_mode_type_3_type_1 = check_data_service_detail_handoff_type_0_outer_vlan_mode_type_3_type_1(data)



                return outer_vlan_mode_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceDetailHandoffType0OuterVlanModeType1 | DataServiceDetailHandoffType0OuterVlanModeType2Type1 | DataServiceDetailHandoffType0OuterVlanModeType3Type1 | None, data)

        outer_vlan_mode = _parse_outer_vlan_mode(d.pop("outerVlanMode"))


        def _parse_s_tag(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        s_tag = _parse_s_tag(d.pop("sTag"))


        def _parse_outer_vlan(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        outer_vlan = _parse_outer_vlan(d.pop("outerVlan"))


        def _parse_inner_vlan(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        inner_vlan = _parse_inner_vlan(d.pop("innerVlan"))


        path_status = check_data_service_detail_handoff_type_0_path_status(d.pop("pathStatus"))




        def _parse_path_applied_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                path_applied_at_type_0 = datetime.datetime.fromisoformat(data)



                return path_applied_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        path_applied_at = _parse_path_applied_at(d.pop("pathAppliedAt"))


        def _parse_billing_starts_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_starts_on_type_0 = datetime.date.fromisoformat(data)



                return billing_starts_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        billing_starts_on = _parse_billing_starts_on(d.pop("billingStartsOn"))


        billing_started = d.pop("billingStarted")

        def _parse_last_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen_at = _parse_last_seen_at(d.pop("lastSeenAt"))


        data_service_detail_handoff_type_0 = cls(
            interconnect_id=interconnect_id,
            port_state=port_state,
            outer_vlan_mode=outer_vlan_mode,
            s_tag=s_tag,
            outer_vlan=outer_vlan,
            inner_vlan=inner_vlan,
            path_status=path_status,
            path_applied_at=path_applied_at,
            billing_starts_on=billing_starts_on,
            billing_started=billing_started,
            last_seen_at=last_seen_at,
        )


        data_service_detail_handoff_type_0.additional_properties = d
        return data_service_detail_handoff_type_0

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
