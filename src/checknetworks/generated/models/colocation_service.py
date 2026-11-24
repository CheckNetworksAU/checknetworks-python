from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.colocation_sell_unit import check_colocation_sell_unit
from ..models.colocation_sell_unit import ColocationSellUnit
from ..models.colocation_service_state import check_colocation_service_state
from ..models.colocation_service_state import ColocationServiceState
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0





T = TypeVar("T", bound="ColocationService")



@_attrs_define
class ColocationService:
    """ One of your colocation services, rack space at one of our sites.

        Attributes:
            id (UUID):
            service_number (str): The service's number, as the portal and your invoices show it.
            site (ColocationSiteReferenceType0 | None): The site, by its code.
            position (str): The rack units the service holds, bottom up, as the portal shows them. Example: U7–U8.
            sell_unit (ColocationSellUnit): The tier: a full rack, a half rack, or 1, 2, 4 or 10 rack units. Full and half
                racks are priced by quote. Example: ru2.
            power_amps (int | None): The power included with the service, in amps. Example: 2.
            state (ColocationServiceState):
            activated_at (datetime.datetime | None):
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
     """

    id: UUID
    service_number: str
    site: ColocationSiteReferenceType0 | None
    position: str
    sell_unit: ColocationSellUnit
    power_amps: int | None
    state: ColocationServiceState
    activated_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0 # noqa: PLC0415
        id = str(self.id)

        service_number = self.service_number

        site: dict[str, Any] | None
        if isinstance(self.site, ColocationSiteReferenceType0):
            site = self.site.to_dict()
        else:
            site = self.site

        position = self.position

        sell_unit: str = self.sell_unit

        power_amps: int | None
        power_amps = self.power_amps

        state: str = self.state

        activated_at: None | str
        if isinstance(self.activated_at, datetime.datetime):
            activated_at = self.activated_at.isoformat()
        else:
            activated_at = self.activated_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "serviceNumber": service_number,
            "site": site,
            "position": position,
            "sellUnit": sell_unit,
            "powerAmps": power_amps,
            "state": state,
            "activatedAt": activated_at,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0 # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        service_number = d.pop("serviceNumber")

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


        position = d.pop("position")

        sell_unit = check_colocation_sell_unit(d.pop("sellUnit"))




        def _parse_power_amps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        power_amps = _parse_power_amps(d.pop("powerAmps"))


        state = check_colocation_service_state(d.pop("state"))




        def _parse_activated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                activated_at_type_0 = datetime.datetime.fromisoformat(data)



                return activated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        activated_at = _parse_activated_at(d.pop("activatedAt"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




        colocation_service = cls(
            id=id,
            service_number=service_number,
            site=site,
            position=position,
            sell_unit=sell_unit,
            power_amps=power_amps,
            state=state,
            activated_at=activated_at,
            created_at=created_at,
            updated_at=updated_at,
        )


        colocation_service.additional_properties = d
        return colocation_service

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
