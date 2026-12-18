from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.transit_order_accepted_prefixes_type_0_accepted_item import TransitOrderAcceptedPrefixesType0AcceptedItem
  from ..models.transit_order_accepted_prefixes_type_0_left_out_item import TransitOrderAcceptedPrefixesType0LeftOutItem





T = TypeVar("T", bound="TransitOrderAcceptedPrefixesType0")



@_attrs_define
class TransitOrderAcceptedPrefixesType0:
    """ For a BGP order, what we found you may announce when we checked the order against the routing registry (IRR) and
    RPKI, as the portal's Accepted Prefixes card shows it. Null until the order is checked, and on a static order. This
    is the check made when the order was built: the routes we refuse now are in `GET
    /transit/services/{serviceNumber}/status`.

        Attributes:
            checked_at (datetime.datetime | None): When the order was checked.
            accepted (list[TransitOrderAcceptedPrefixesType0AcceptedItem]): Each route we accept from you.
            left_out (list[TransitOrderAcceptedPrefixesType0LeftOutItem]): Each route we do not accept, and why.
     """

    checked_at: datetime.datetime | None
    accepted: list[TransitOrderAcceptedPrefixesType0AcceptedItem]
    left_out: list[TransitOrderAcceptedPrefixesType0LeftOutItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_order_accepted_prefixes_type_0_accepted_item import TransitOrderAcceptedPrefixesType0AcceptedItem # noqa: PLC0415
        from ..models.transit_order_accepted_prefixes_type_0_left_out_item import TransitOrderAcceptedPrefixesType0LeftOutItem # noqa: PLC0415
        checked_at: None | str
        if isinstance(self.checked_at, datetime.datetime):
            checked_at = self.checked_at.isoformat()
        else:
            checked_at = self.checked_at

        accepted = []
        for accepted_item_data in self.accepted:
            accepted_item = accepted_item_data.to_dict()
            accepted.append(accepted_item)



        left_out = []
        for left_out_item_data in self.left_out:
            left_out_item = left_out_item_data.to_dict()
            left_out.append(left_out_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "checkedAt": checked_at,
            "accepted": accepted,
            "leftOut": left_out,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_order_accepted_prefixes_type_0_accepted_item import TransitOrderAcceptedPrefixesType0AcceptedItem # noqa: PLC0415
        from ..models.transit_order_accepted_prefixes_type_0_left_out_item import TransitOrderAcceptedPrefixesType0LeftOutItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_checked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_at_type_0 = datetime.datetime.fromisoformat(data)



                return checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        checked_at = _parse_checked_at(d.pop("checkedAt"))


        accepted = []
        _accepted = d.pop("accepted")
        for accepted_item_data in (_accepted):
            accepted_item = TransitOrderAcceptedPrefixesType0AcceptedItem.from_dict(accepted_item_data)



            accepted.append(accepted_item)


        left_out = []
        _left_out = d.pop("leftOut")
        for left_out_item_data in (_left_out):
            left_out_item = TransitOrderAcceptedPrefixesType0LeftOutItem.from_dict(left_out_item_data)



            left_out.append(left_out_item)


        transit_order_accepted_prefixes_type_0 = cls(
            checked_at=checked_at,
            accepted=accepted,
            left_out=left_out,
        )


        transit_order_accepted_prefixes_type_0.additional_properties = d
        return transit_order_accepted_prefixes_type_0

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
