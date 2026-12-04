from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_usage_row_network import check_data_usage_row_network
from ..models.data_usage_row_network import DataUsageRowNetwork
from typing import cast






T = TypeVar("T", bound="DataUsageRow")



@_attrs_define
class DataUsageRow:
    """ 
        Attributes:
            id (str): The service's product reference. It is a PRI or an Opticomm product. Example: PRI000123456789.
            network (DataUsageRowNetwork):
            end_user (None | str): The end user's public number, or null when none is assigned. Example: 100042.
            download_bytes (int): Bytes sent to the end user in the month.
            upload_bytes (int): Bytes the end user sent in the month.
            total_bytes (int):
            allowance_bytes (int | None): The plan's monthly allowance, or null for an unlimited plan.
            percent_used (int | None): The total as a percentage of the allowance, as a whole number rounded
                down, as your portal and our usage notices measure it. Null with no
                allowance.
                 Example: 42.
            complete (bool): False for the current month, which is counted up to now.
     """

    id: str
    network: DataUsageRowNetwork
    end_user: None | str
    download_bytes: int
    upload_bytes: int
    total_bytes: int
    allowance_bytes: int | None
    percent_used: int | None
    complete: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        network: str = self.network

        end_user: None | str
        end_user = self.end_user

        download_bytes = self.download_bytes

        upload_bytes = self.upload_bytes

        total_bytes = self.total_bytes

        allowance_bytes: int | None
        allowance_bytes = self.allowance_bytes

        percent_used: int | None
        percent_used = self.percent_used

        complete = self.complete


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "network": network,
            "endUser": end_user,
            "downloadBytes": download_bytes,
            "uploadBytes": upload_bytes,
            "totalBytes": total_bytes,
            "allowanceBytes": allowance_bytes,
            "percentUsed": percent_used,
            "complete": complete,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        network = check_data_usage_row_network(d.pop("network"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        download_bytes = d.pop("downloadBytes")

        upload_bytes = d.pop("uploadBytes")

        total_bytes = d.pop("totalBytes")

        def _parse_allowance_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        allowance_bytes = _parse_allowance_bytes(d.pop("allowanceBytes"))


        def _parse_percent_used(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        percent_used = _parse_percent_used(d.pop("percentUsed"))


        complete = d.pop("complete")

        data_usage_row = cls(
            id=id,
            network=network,
            end_user=end_user,
            download_bytes=download_bytes,
            upload_bytes=upload_bytes,
            total_bytes=total_bytes,
            allowance_bytes=allowance_bytes,
            percent_used=percent_used,
            complete=complete,
        )


        data_usage_row.additional_properties = d
        return data_usage_row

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
