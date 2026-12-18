from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_ipv_4_result_result_ipv_4_type_type_1 import check_data_service_ipv_4_result_result_ipv_4_type_type_1
from ..models.data_service_ipv_4_result_result_ipv_4_type_type_1 import DataServiceIpv4ResultResultIpv4TypeType1
from ..models.data_service_ipv_4_result_result_ipv_4_type_type_2_type_1 import check_data_service_ipv_4_result_result_ipv_4_type_type_2_type_1
from ..models.data_service_ipv_4_result_result_ipv_4_type_type_2_type_1 import DataServiceIpv4ResultResultIpv4TypeType2Type1
from ..models.data_service_ipv_4_result_result_ipv_4_type_type_3_type_1 import check_data_service_ipv_4_result_result_ipv_4_type_type_3_type_1
from ..models.data_service_ipv_4_result_result_ipv_4_type_type_3_type_1 import DataServiceIpv4ResultResultIpv4TypeType3Type1
from ..models.data_service_ipv_4_result_result_status import check_data_service_ipv_4_result_result_status
from ..models.data_service_ipv_4_result_result_status import DataServiceIpv4ResultResultStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.data_service_ipv_4_request import DataServiceIpv4Request





T = TypeVar("T", bound="DataServiceIpv4ResultResult")



@_attrs_define
class DataServiceIpv4ResultResult:
    """ 
        Attributes:
            id (str): The service's product reference. Example: PRI000123456789.
            status (DataServiceIpv4ResultResultStatus): `changed` when the type changed now, `unchanged` when it was already
                that type, `pending` when dynamic public waits for our approval, or a static address waits for us to add or
                remove it where the network gives the address. Example: pending.
            ipv_4_type (DataServiceIpv4ResultResultIpv4TypeType1 | DataServiceIpv4ResultResultIpv4TypeType2Type1 |
                DataServiceIpv4ResultResultIpv4TypeType3Type1 | None): The service's IPv4 type now, as `ipv4Type` on the
                service. Example: cgnat.
            ipv_4_request (DataServiceIpv4Request | None | Unset): The service's latest request, or null.
     """

    id: str
    status: DataServiceIpv4ResultResultStatus
    ipv_4_type: DataServiceIpv4ResultResultIpv4TypeType1 | DataServiceIpv4ResultResultIpv4TypeType2Type1 | DataServiceIpv4ResultResultIpv4TypeType3Type1 | None
    ipv_4_request: DataServiceIpv4Request | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_ipv_4_request import DataServiceIpv4Request # noqa: PLC0415
        id = self.id

        status: str = self.status

        ipv_4_type: None | str
        if isinstance(self.ipv_4_type, str):
            ipv_4_type = self.ipv_4_type
        elif isinstance(self.ipv_4_type, str):
            ipv_4_type = self.ipv_4_type
        elif isinstance(self.ipv_4_type, str):
            ipv_4_type = self.ipv_4_type
        else:
            ipv_4_type = self.ipv_4_type

        ipv_4_request: dict[str, Any] | None | Unset
        if isinstance(self.ipv_4_request, Unset):
            ipv_4_request = UNSET
        elif isinstance(self.ipv_4_request, DataServiceIpv4Request):
            ipv_4_request = self.ipv_4_request.to_dict()
        else:
            ipv_4_request = self.ipv_4_request


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "ipv4Type": ipv_4_type,
        })
        if ipv_4_request is not UNSET:
            field_dict["ipv4Request"] = ipv_4_request

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_ipv_4_request import DataServiceIpv4Request # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        status = check_data_service_ipv_4_result_result_status(d.pop("status"))




        def _parse_ipv_4_type(data: object) -> DataServiceIpv4ResultResultIpv4TypeType1 | DataServiceIpv4ResultResultIpv4TypeType2Type1 | DataServiceIpv4ResultResultIpv4TypeType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_1 = check_data_service_ipv_4_result_result_ipv_4_type_type_1(data)



                return ipv_4_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_2_type_1 = check_data_service_ipv_4_result_result_ipv_4_type_type_2_type_1(data)



                return ipv_4_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_3_type_1 = check_data_service_ipv_4_result_result_ipv_4_type_type_3_type_1(data)



                return ipv_4_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceIpv4ResultResultIpv4TypeType1 | DataServiceIpv4ResultResultIpv4TypeType2Type1 | DataServiceIpv4ResultResultIpv4TypeType3Type1 | None, data)

        ipv_4_type = _parse_ipv_4_type(d.pop("ipv4Type"))


        def _parse_ipv_4_request(data: object) -> DataServiceIpv4Request | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ipv_4_request_type_0 = DataServiceIpv4Request.from_dict(data)



                return ipv_4_request_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceIpv4Request | None | Unset, data)

        ipv_4_request = _parse_ipv_4_request(d.pop("ipv4Request", UNSET))


        data_service_ipv_4_result_result = cls(
            id=id,
            status=status,
            ipv_4_type=ipv_4_type,
            ipv_4_request=ipv_4_request,
        )


        data_service_ipv_4_result_result.additional_properties = d
        return data_service_ipv_4_result_result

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
