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
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0
  from ..models.metadata import Metadata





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
            external_ref (None | str): Your own reference for this object, such as your customer or job id. It saves you
                keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on your
                account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a trunk
                and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count as one
                kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The list's
                `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an
                SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata): Your own key-value pairs on this object. You can set at most 20 keys. Each key can be up to
                40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send them
                back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or null to
                clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            end_user (None | str): The end user the service is for, by number, or null. A label for your own records only.
                We do not bill the end user for it, it is not shown in the end user's portal, and suspending or cutting off the
                end user does not touch it. Example: 100042.
            activated_at (datetime.datetime | None):
            cancellation_requested_at (datetime.datetime | None): When you asked us to cancel the service, or null. The
                service stays live and billed until our staff remove the equipment and decommission it. `state` is then
                `decommissioned`. Null again once you withdraw the request with `DELETE /colocation/services/{id}/cancellation-
                request`.
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            product_sku (str | Unset): The product the service's sell unit bills against. Your price for it is the row with
                this `productSku` on `GET /account/pricing`. Example: COLO_RACK_RU2.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
     """

    id: UUID
    service_number: str
    site: ColocationSiteReferenceType0 | None
    position: str
    sell_unit: ColocationSellUnit
    power_amps: int | None
    state: ColocationServiceState
    external_ref: None | str
    metadata: Metadata
    end_user: None | str
    activated_at: datetime.datetime | None
    cancellation_requested_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    product_sku: str | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0 # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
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

        external_ref: None | str
        external_ref = self.external_ref

        metadata = self.metadata.to_dict()

        end_user: None | str
        end_user = self.end_user

        activated_at: None | str
        if isinstance(self.activated_at, datetime.datetime):
            activated_at = self.activated_at.isoformat()
        else:
            activated_at = self.activated_at

        cancellation_requested_at: None | str
        if isinstance(self.cancellation_requested_at, datetime.datetime):
            cancellation_requested_at = self.cancellation_requested_at.isoformat()
        else:
            cancellation_requested_at = self.cancellation_requested_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        product_sku = self.product_sku

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand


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
            "externalRef": external_ref,
            "metadata": metadata,
            "endUser": end_user,
            "activatedAt": activated_at,
            "cancellationRequestedAt": cancellation_requested_at,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if brand is not UNSET:
            field_dict["brand"] = brand

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.colocation_site_reference_type_0 import ColocationSiteReferenceType0 # noqa: PLC0415
        from ..models.metadata import Metadata # noqa: PLC0415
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




        def _parse_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_ref = _parse_external_ref(d.pop("externalRef"))


        metadata = Metadata.from_dict(d.pop("metadata"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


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


        def _parse_cancellation_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancellation_requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return cancellation_requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        cancellation_requested_at = _parse_cancellation_requested_at(d.pop("cancellationRequestedAt"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




        product_sku = d.pop("productSku", UNSET)

        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_brand_id_type_0 = UUID(data)



                return componentsschemas_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        colocation_service = cls(
            id=id,
            service_number=service_number,
            site=site,
            position=position,
            sell_unit=sell_unit,
            power_amps=power_amps,
            state=state,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            activated_at=activated_at,
            cancellation_requested_at=cancellation_requested_at,
            created_at=created_at,
            updated_at=updated_at,
            product_sku=product_sku,
            brand=brand,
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
