from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_detail_session_type_0_source import check_data_service_detail_session_type_0_source
from ..models.data_service_detail_session_type_0_source import DataServiceDetailSessionType0Source
from ..models.data_service_detail_session_type_0_status import check_data_service_detail_session_type_0_status
from ..models.data_service_detail_session_type_0_status import DataServiceDetailSessionType0Status
from typing import cast






T = TypeVar("T", bound="DataServiceDetailSessionType0")



@_attrs_define
class DataServiceDetailSessionType0:
    """ Whether the service is connected right now. Null for a service that is not Live.

        Attributes:
            status (DataServiceDetailSessionType0Status): `Available` means `online` answers. `Unavailable` means the
                network did not answer just now. Try again. `OnRequest` means this network has no live status we can read
                without starting a test there. Ask `GET /data/radius/{ref}/online` with the service's `radiusUser`.
                `NotOnOurRadius` means the service is handed to you at layer 2 on your interconnect and never logs on to our
                RADIUS, so it has no live status here.
            online (bool | None): Whether a session is up. Null unless `status` is Available.
            source (DataServiceDetailSessionType0Source): Where we read the status.
     """

    status: DataServiceDetailSessionType0Status
    online: bool | None
    source: DataServiceDetailSessionType0Source
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        online: bool | None
        online = self.online

        source: str = self.source


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "online": online,
            "source": source,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_data_service_detail_session_type_0_status(d.pop("status"))




        def _parse_online(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        online = _parse_online(d.pop("online"))


        source = check_data_service_detail_session_type_0_source(d.pop("source"))




        data_service_detail_session_type_0 = cls(
            status=status,
            online=online,
            source=source,
        )


        data_service_detail_session_type_0.additional_properties = d
        return data_service_detail_session_type_0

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
