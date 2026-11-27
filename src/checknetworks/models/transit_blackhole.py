from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_blackhole_placed_by import check_transit_blackhole_placed_by
from ..models.transit_blackhole_placed_by import TransitBlackholePlacedBy
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="TransitBlackhole")



@_attrs_define
class TransitBlackhole:
    """ A blackhole on one address of an IP transit service. All traffic to the address is dropped at our border until the
    blackhole expires or is released.

        Attributes:
            id (UUID): The blackhole's ID. Use it to release the blackhole. Example: 6f0c2d5e-3b1a-4c8e-9a47-2d1f5b7c9e10.
            service_number (str): The IP transit service the address belongs to. Example: IPT612021859279.
            address (str): The blackholed address, IPv4 or IPv6. Example: 203.0.113.5.
            route (str): The address as the host route that is dropped, a `/32` or a `/128`. Example: 203.0.113.5/32.
            placed_by (TransitBlackholePlacedBy): `customer` when your portal user or API key placed it, `staff` when Check
                Networks did.
            placed_at (datetime.datetime):
            reason (None | str | Unset): The reason you gave when you placed it. Always `null` on one Check Networks placed.
                Example: Volumetric attack.
            expires_at (datetime.datetime | None | Unset): When the blackhole lifts by itself. One you place always has an
                expiry; one Check Networks places may have none.
            released_at (datetime.datetime | None | Unset): When it was released or expired. `null` while it is in force.
     """

    id: UUID
    service_number: str
    address: str
    route: str
    placed_by: TransitBlackholePlacedBy
    placed_at: datetime.datetime
    reason: None | str | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    released_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        service_number = self.service_number

        address = self.address

        route = self.route

        placed_by: str = self.placed_by

        placed_at = self.placed_at.isoformat()

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        released_at: None | str | Unset
        if isinstance(self.released_at, Unset):
            released_at = UNSET
        elif isinstance(self.released_at, datetime.datetime):
            released_at = self.released_at.isoformat()
        else:
            released_at = self.released_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "serviceNumber": service_number,
            "address": address,
            "route": route,
            "placedBy": placed_by,
            "placedAt": placed_at,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if released_at is not UNSET:
            field_dict["releasedAt"] = released_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        service_number = d.pop("serviceNumber")

        address = d.pop("address")

        route = d.pop("route")

        placed_by = check_transit_blackhole_placed_by(d.pop("placedBy"))




        placed_at = datetime.datetime.fromisoformat(d.pop("placedAt"))




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))


        def _parse_released_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                released_at_type_0 = datetime.datetime.fromisoformat(data)



                return released_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        released_at = _parse_released_at(d.pop("releasedAt", UNSET))


        transit_blackhole = cls(
            id=id,
            service_number=service_number,
            address=address,
            route=route,
            placed_by=placed_by,
            placed_at=placed_at,
            reason=reason,
            expires_at=expires_at,
            released_at=released_at,
        )


        transit_blackhole.additional_properties = d
        return transit_blackhole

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
