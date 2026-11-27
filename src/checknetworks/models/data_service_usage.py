from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.data_service_usage_days_item import DataServiceUsageDaysItem





T = TypeVar("T", bound="DataServiceUsage")



@_attrs_define
class DataServiceUsage:
    """ One month of a service's data usage, by day. Usage is reported, never charged.

        Attributes:
            id (str): The service's product reference. Example: PRI000123456789.
            period (str): The month, `YYYY-MM`. Example: 2026-10.
            from_ (datetime.datetime): The start of the billing month, in your bill's time zone or the one you sent in `CN-
                Time-Zone`. It carries the zone's offset. Example: 2026-10-01T00:00:00+10:00.
            to (datetime.datetime): The end of the billing month, or now for the current month, in the same zone as `from`.
                Example: 2026-10-31T23:59:59+10:00.
            complete (bool): False for the current month, which is still counting.
            download_bytes (int): Bytes sent to the service.
            upload_bytes (int): Bytes sent from the service.
            total_bytes (int):
            allowance_bytes (int | None): The plan's included data, if it has a figure. Null for unlimited.
            days (list[DataServiceUsageDaysItem]): One entry per day with usage, oldest first.
     """

    id: str
    period: str
    from_: datetime.datetime
    to: datetime.datetime
    complete: bool
    download_bytes: int
    upload_bytes: int
    total_bytes: int
    allowance_bytes: int | None
    days: list[DataServiceUsageDaysItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_usage_days_item import DataServiceUsageDaysItem # noqa: PLC0415
        id = self.id

        period = self.period

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        complete = self.complete

        download_bytes = self.download_bytes

        upload_bytes = self.upload_bytes

        total_bytes = self.total_bytes

        allowance_bytes: int | None
        allowance_bytes = self.allowance_bytes

        days = []
        for days_item_data in self.days:
            days_item = days_item_data.to_dict()
            days.append(days_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "period": period,
            "from": from_,
            "to": to,
            "complete": complete,
            "downloadBytes": download_bytes,
            "uploadBytes": upload_bytes,
            "totalBytes": total_bytes,
            "allowanceBytes": allowance_bytes,
            "days": days,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_usage_days_item import DataServiceUsageDaysItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        period = d.pop("period")

        from_ = datetime.datetime.fromisoformat(d.pop("from"))




        to = datetime.datetime.fromisoformat(d.pop("to"))




        complete = d.pop("complete")

        download_bytes = d.pop("downloadBytes")

        upload_bytes = d.pop("uploadBytes")

        total_bytes = d.pop("totalBytes")

        def _parse_allowance_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        allowance_bytes = _parse_allowance_bytes(d.pop("allowanceBytes"))


        days = []
        _days = d.pop("days")
        for days_item_data in (_days):
            days_item = DataServiceUsageDaysItem.from_dict(days_item_data)



            days.append(days_item)


        data_service_usage = cls(
            id=id,
            period=period,
            from_=from_,
            to=to,
            complete=complete,
            download_bytes=download_bytes,
            upload_bytes=upload_bytes,
            total_bytes=total_bytes,
            allowance_bytes=allowance_bytes,
            days=days,
        )


        data_service_usage.additional_properties = d
        return data_service_usage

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
