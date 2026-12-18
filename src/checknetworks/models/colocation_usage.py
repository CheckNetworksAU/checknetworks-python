from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.colocation_usage_data import ColocationUsageData





T = TypeVar("T", bound="ColocationUsage")



@_attrs_define
class ColocationUsage:
    """ One month's usage on a colocation service. A figure we have not measured is null, never zero.

        Attributes:
            id (UUID): The colocation service's id.
            service_number (str):
            period (str):  Example: 2026-11.
            from_ (datetime.datetime): The start of the month, Brisbane time, as bills count it.
            to (datetime.datetime): The end of the month, Brisbane time.
            data (ColocationUsageData): Data use on the service's included transit.
     """

    id: UUID
    service_number: str
    period: str
    from_: datetime.datetime
    to: datetime.datetime
    data: ColocationUsageData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.colocation_usage_data import ColocationUsageData # noqa: PLC0415
        id = str(self.id)

        service_number = self.service_number

        period = self.period

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        data = self.data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "serviceNumber": service_number,
            "period": period,
            "from": from_,
            "to": to,
            "data": data,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.colocation_usage_data import ColocationUsageData # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        service_number = d.pop("serviceNumber")

        period = d.pop("period")

        from_ = datetime.datetime.fromisoformat(d.pop("from"))




        to = datetime.datetime.fromisoformat(d.pop("to"))




        data = ColocationUsageData.from_dict(d.pop("data"))




        colocation_usage = cls(
            id=id,
            service_number=service_number,
            period=period,
            from_=from_,
            to=to,
            data=data,
        )


        colocation_usage.additional_properties = d
        return colocation_usage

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
