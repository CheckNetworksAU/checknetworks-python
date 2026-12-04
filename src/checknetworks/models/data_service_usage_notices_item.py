from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_usage_notices_item_method import check_data_service_usage_notices_item_method
from ..models.data_service_usage_notices_item_method import DataServiceUsageNoticesItemMethod
from ..models.data_service_usage_notices_item_tier import check_data_service_usage_notices_item_tier
from ..models.data_service_usage_notices_item_tier import DataServiceUsageNoticesItemTier
from typing import cast
import datetime






T = TypeVar("T", bound="DataServiceUsageNoticesItem")



@_attrs_define
class DataServiceUsageNoticesItem:
    """ 
        Attributes:
            tier (DataServiceUsageNoticesItemTier): The percentage reached.
            method (DataServiceUsageNoticesItemMethod): How it was sent.
            sent_at (datetime.datetime | None):
     """

    tier: DataServiceUsageNoticesItemTier
    method: DataServiceUsageNoticesItemMethod
    sent_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        tier: int = self.tier

        method: str = self.method

        sent_at: None | str
        if isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "tier": tier,
            "method": method,
            "sentAt": sent_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tier = check_data_service_usage_notices_item_tier(d.pop("tier"))




        method = check_data_service_usage_notices_item_method(d.pop("method"))




        def _parse_sent_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        sent_at = _parse_sent_at(d.pop("sentAt"))


        data_service_usage_notices_item = cls(
            tier=tier,
            method=method,
            sent_at=sent_at,
        )


        data_service_usage_notices_item.additional_properties = d
        return data_service_usage_notices_item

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
