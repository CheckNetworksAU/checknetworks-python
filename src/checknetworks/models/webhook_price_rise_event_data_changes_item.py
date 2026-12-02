from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.webhook_price_rise_event_data_changes_item_band_type_0 import WebhookPriceRiseEventDataChangesItemBandType0
  from ..models.webhook_price_rise_event_data_changes_item_services_item import WebhookPriceRiseEventDataChangesItemServicesItem





T = TypeVar("T", bound="WebhookPriceRiseEventDataChangesItem")



@_attrs_define
class WebhookPriceRiseEventDataChangesItem:
    """ One rise. A recurring price carries `oldPrice*` and `newPrice*`. A metered price carries `oldUnitPrice*` and
    `newUnitPrice*`. The side a product is not priced on is null. Unit prices go to 5 decimal places.

        Attributes:
            product_id (UUID): The product's public id, as the retail price book returns it.
            product_name (str):
            effective_from (datetime.date):
            services (list[WebhookPriceRiseEventDataChangesItemServicesItem]): The services the rise reaches.
            product_sku (None | str | Unset):
            old_price_ex_gst (None | str | Unset):  Example: 50.00.
            old_price_gst (None | str | Unset):  Example: 5.00.
            old_price_inc_gst (None | str | Unset):  Example: 55.00.
            new_price_ex_gst (None | str | Unset):  Example: 55.00.
            new_price_gst (None | str | Unset):  Example: 5.50.
            new_price_inc_gst (None | str | Unset):  Example: 60.50.
            old_unit_price_ex_gst (None | str | Unset):
            old_unit_price_gst (None | str | Unset):
            old_unit_price_inc_gst (None | str | Unset):
            new_unit_price_ex_gst (None | str | Unset):
            new_unit_price_gst (None | str | Unset):
            new_unit_price_inc_gst (None | str | Unset):
            band (None | Unset | WebhookPriceRiseEventDataChangesItemBandType0): The volume band the unit price rises in,
                when the product is priced in bands by quantity. Null for a price that does not depend on quantity.
     """

    product_id: UUID
    product_name: str
    effective_from: datetime.date
    services: list[WebhookPriceRiseEventDataChangesItemServicesItem]
    product_sku: None | str | Unset = UNSET
    old_price_ex_gst: None | str | Unset = UNSET
    old_price_gst: None | str | Unset = UNSET
    old_price_inc_gst: None | str | Unset = UNSET
    new_price_ex_gst: None | str | Unset = UNSET
    new_price_gst: None | str | Unset = UNSET
    new_price_inc_gst: None | str | Unset = UNSET
    old_unit_price_ex_gst: None | str | Unset = UNSET
    old_unit_price_gst: None | str | Unset = UNSET
    old_unit_price_inc_gst: None | str | Unset = UNSET
    new_unit_price_ex_gst: None | str | Unset = UNSET
    new_unit_price_gst: None | str | Unset = UNSET
    new_unit_price_inc_gst: None | str | Unset = UNSET
    band: None | Unset | WebhookPriceRiseEventDataChangesItemBandType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_price_rise_event_data_changes_item_band_type_0 import WebhookPriceRiseEventDataChangesItemBandType0 # noqa: PLC0415
        from ..models.webhook_price_rise_event_data_changes_item_services_item import WebhookPriceRiseEventDataChangesItemServicesItem # noqa: PLC0415
        product_id = str(self.product_id)

        product_name = self.product_name

        effective_from = self.effective_from.isoformat()

        services = []
        for services_item_data in self.services:
            services_item = services_item_data.to_dict()
            services.append(services_item)



        product_sku: None | str | Unset
        if isinstance(self.product_sku, Unset):
            product_sku = UNSET
        else:
            product_sku = self.product_sku

        old_price_ex_gst: None | str | Unset
        if isinstance(self.old_price_ex_gst, Unset):
            old_price_ex_gst = UNSET
        else:
            old_price_ex_gst = self.old_price_ex_gst

        old_price_gst: None | str | Unset
        if isinstance(self.old_price_gst, Unset):
            old_price_gst = UNSET
        else:
            old_price_gst = self.old_price_gst

        old_price_inc_gst: None | str | Unset
        if isinstance(self.old_price_inc_gst, Unset):
            old_price_inc_gst = UNSET
        else:
            old_price_inc_gst = self.old_price_inc_gst

        new_price_ex_gst: None | str | Unset
        if isinstance(self.new_price_ex_gst, Unset):
            new_price_ex_gst = UNSET
        else:
            new_price_ex_gst = self.new_price_ex_gst

        new_price_gst: None | str | Unset
        if isinstance(self.new_price_gst, Unset):
            new_price_gst = UNSET
        else:
            new_price_gst = self.new_price_gst

        new_price_inc_gst: None | str | Unset
        if isinstance(self.new_price_inc_gst, Unset):
            new_price_inc_gst = UNSET
        else:
            new_price_inc_gst = self.new_price_inc_gst

        old_unit_price_ex_gst: None | str | Unset
        if isinstance(self.old_unit_price_ex_gst, Unset):
            old_unit_price_ex_gst = UNSET
        else:
            old_unit_price_ex_gst = self.old_unit_price_ex_gst

        old_unit_price_gst: None | str | Unset
        if isinstance(self.old_unit_price_gst, Unset):
            old_unit_price_gst = UNSET
        else:
            old_unit_price_gst = self.old_unit_price_gst

        old_unit_price_inc_gst: None | str | Unset
        if isinstance(self.old_unit_price_inc_gst, Unset):
            old_unit_price_inc_gst = UNSET
        else:
            old_unit_price_inc_gst = self.old_unit_price_inc_gst

        new_unit_price_ex_gst: None | str | Unset
        if isinstance(self.new_unit_price_ex_gst, Unset):
            new_unit_price_ex_gst = UNSET
        else:
            new_unit_price_ex_gst = self.new_unit_price_ex_gst

        new_unit_price_gst: None | str | Unset
        if isinstance(self.new_unit_price_gst, Unset):
            new_unit_price_gst = UNSET
        else:
            new_unit_price_gst = self.new_unit_price_gst

        new_unit_price_inc_gst: None | str | Unset
        if isinstance(self.new_unit_price_inc_gst, Unset):
            new_unit_price_inc_gst = UNSET
        else:
            new_unit_price_inc_gst = self.new_unit_price_inc_gst

        band: dict[str, Any] | None | Unset
        if isinstance(self.band, Unset):
            band = UNSET
        elif isinstance(self.band, WebhookPriceRiseEventDataChangesItemBandType0):
            band = self.band.to_dict()
        else:
            band = self.band


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "productId": product_id,
            "productName": product_name,
            "effectiveFrom": effective_from,
            "services": services,
        })
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if old_price_ex_gst is not UNSET:
            field_dict["oldPriceExGst"] = old_price_ex_gst
        if old_price_gst is not UNSET:
            field_dict["oldPriceGst"] = old_price_gst
        if old_price_inc_gst is not UNSET:
            field_dict["oldPriceIncGst"] = old_price_inc_gst
        if new_price_ex_gst is not UNSET:
            field_dict["newPriceExGst"] = new_price_ex_gst
        if new_price_gst is not UNSET:
            field_dict["newPriceGst"] = new_price_gst
        if new_price_inc_gst is not UNSET:
            field_dict["newPriceIncGst"] = new_price_inc_gst
        if old_unit_price_ex_gst is not UNSET:
            field_dict["oldUnitPriceExGst"] = old_unit_price_ex_gst
        if old_unit_price_gst is not UNSET:
            field_dict["oldUnitPriceGst"] = old_unit_price_gst
        if old_unit_price_inc_gst is not UNSET:
            field_dict["oldUnitPriceIncGst"] = old_unit_price_inc_gst
        if new_unit_price_ex_gst is not UNSET:
            field_dict["newUnitPriceExGst"] = new_unit_price_ex_gst
        if new_unit_price_gst is not UNSET:
            field_dict["newUnitPriceGst"] = new_unit_price_gst
        if new_unit_price_inc_gst is not UNSET:
            field_dict["newUnitPriceIncGst"] = new_unit_price_inc_gst
        if band is not UNSET:
            field_dict["band"] = band

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_price_rise_event_data_changes_item_band_type_0 import WebhookPriceRiseEventDataChangesItemBandType0 # noqa: PLC0415
        from ..models.webhook_price_rise_event_data_changes_item_services_item import WebhookPriceRiseEventDataChangesItemServicesItem # noqa: PLC0415
        d = dict(src_dict)
        product_id = UUID(d.pop("productId"))




        product_name = d.pop("productName")

        effective_from = datetime.date.fromisoformat(d.pop("effectiveFrom"))




        services = []
        _services = d.pop("services")
        for services_item_data in (_services):
            services_item = WebhookPriceRiseEventDataChangesItemServicesItem.from_dict(services_item_data)



            services.append(services_item)


        def _parse_product_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_sku = _parse_product_sku(d.pop("productSku", UNSET))


        def _parse_old_price_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        old_price_ex_gst = _parse_old_price_ex_gst(d.pop("oldPriceExGst", UNSET))


        def _parse_old_price_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        old_price_gst = _parse_old_price_gst(d.pop("oldPriceGst", UNSET))


        def _parse_old_price_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        old_price_inc_gst = _parse_old_price_inc_gst(d.pop("oldPriceIncGst", UNSET))


        def _parse_new_price_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_price_ex_gst = _parse_new_price_ex_gst(d.pop("newPriceExGst", UNSET))


        def _parse_new_price_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_price_gst = _parse_new_price_gst(d.pop("newPriceGst", UNSET))


        def _parse_new_price_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_price_inc_gst = _parse_new_price_inc_gst(d.pop("newPriceIncGst", UNSET))


        def _parse_old_unit_price_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        old_unit_price_ex_gst = _parse_old_unit_price_ex_gst(d.pop("oldUnitPriceExGst", UNSET))


        def _parse_old_unit_price_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        old_unit_price_gst = _parse_old_unit_price_gst(d.pop("oldUnitPriceGst", UNSET))


        def _parse_old_unit_price_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        old_unit_price_inc_gst = _parse_old_unit_price_inc_gst(d.pop("oldUnitPriceIncGst", UNSET))


        def _parse_new_unit_price_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_unit_price_ex_gst = _parse_new_unit_price_ex_gst(d.pop("newUnitPriceExGst", UNSET))


        def _parse_new_unit_price_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_unit_price_gst = _parse_new_unit_price_gst(d.pop("newUnitPriceGst", UNSET))


        def _parse_new_unit_price_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_unit_price_inc_gst = _parse_new_unit_price_inc_gst(d.pop("newUnitPriceIncGst", UNSET))


        def _parse_band(data: object) -> None | Unset | WebhookPriceRiseEventDataChangesItemBandType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                band_type_0 = WebhookPriceRiseEventDataChangesItemBandType0.from_dict(data)



                return band_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookPriceRiseEventDataChangesItemBandType0, data)

        band = _parse_band(d.pop("band", UNSET))


        webhook_price_rise_event_data_changes_item = cls(
            product_id=product_id,
            product_name=product_name,
            effective_from=effective_from,
            services=services,
            product_sku=product_sku,
            old_price_ex_gst=old_price_ex_gst,
            old_price_gst=old_price_gst,
            old_price_inc_gst=old_price_inc_gst,
            new_price_ex_gst=new_price_ex_gst,
            new_price_gst=new_price_gst,
            new_price_inc_gst=new_price_inc_gst,
            old_unit_price_ex_gst=old_unit_price_ex_gst,
            old_unit_price_gst=old_unit_price_gst,
            old_unit_price_inc_gst=old_unit_price_inc_gst,
            new_unit_price_ex_gst=new_unit_price_ex_gst,
            new_unit_price_gst=new_unit_price_gst,
            new_unit_price_inc_gst=new_unit_price_inc_gst,
            band=band,
        )


        webhook_price_rise_event_data_changes_item.additional_properties = d
        return webhook_price_rise_event_data_changes_item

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
