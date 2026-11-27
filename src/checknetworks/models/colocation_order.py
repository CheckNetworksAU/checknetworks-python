from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.colocation_order_status import check_colocation_order_status
from ..models.colocation_order_status import ColocationOrderStatus
from ..models.colocation_sell_unit import check_colocation_sell_unit
from ..models.colocation_sell_unit import ColocationSellUnit
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0





T = TypeVar("T", bound="ColocationOrder")



@_attrs_define
class ColocationOrder:
    """ A colocation order. We assign the rack and rack units, and the service then appears on `GET /colocation/services`.

        Attributes:
            id (UUID):
            status (ColocationOrderStatus):
            site (ColocationSiteReferenceType0 | None): The site, by its code.
            sell_unit (ColocationSellUnit): The tier: a full rack, a half rack, or 1, 2, 4 or 10 rack units. Full and half
                racks are priced by quote. Example: ru2.
            requested_power_amps (int | None):
            notes (None | str):
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
     """

    id: UUID
    status: ColocationOrderStatus
    site: ColocationSiteReferenceType0 | None
    sell_unit: ColocationSellUnit
    requested_power_amps: int | None
    notes: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0 # noqa: PLC0415
        id = str(self.id)

        status: str = self.status

        site: dict[str, Any] | None
        if isinstance(self.site, ColocationSiteReferenceType0):
            site = self.site.to_dict()
        else:
            site = self.site

        sell_unit: str = self.sell_unit

        requested_power_amps: int | None
        requested_power_amps = self.requested_power_amps

        notes: None | str
        notes = self.notes

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "site": site,
            "sellUnit": sell_unit,
            "requestedPowerAmps": requested_power_amps,
            "notes": notes,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0 # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_colocation_order_status(d.pop("status"))




        def _parse_site(data: object) -> ColocationSiteReferenceType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_colocation_site_reference_type_0 = ColocationSiteReferenceType0.from_dict(data)



                return componentsschemas_colocation_site_reference_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ColocationSiteReferenceType0 | None, data)

        site = _parse_site(d.pop("site"))


        sell_unit = check_colocation_sell_unit(d.pop("sellUnit"))




        def _parse_requested_power_amps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        requested_power_amps = _parse_requested_power_amps(d.pop("requestedPowerAmps"))


        def _parse_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notes = _parse_notes(d.pop("notes"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




        colocation_order = cls(
            id=id,
            status=status,
            site=site,
            sell_unit=sell_unit,
            requested_power_amps=requested_power_amps,
            notes=notes,
            created_at=created_at,
            updated_at=updated_at,
        )


        colocation_order.additional_properties = d
        return colocation_order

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
