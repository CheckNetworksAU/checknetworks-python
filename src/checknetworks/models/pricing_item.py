from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pricing_item_tiers_item import PricingItemTiersItem





T = TypeVar("T", bound="PricingItem")



@_attrs_define
class PricingItem:
    """ One product at the price you pay us, as the portal's Pricing page shows it, with any volume tiers and the tier your
    current quantity sits in.

        Attributes:
            display_name (str | Unset): The Friendly/Display Name of the Product/Service
            setup (str | Unset): The upfront price without GST. Deprecated: read `setupExGst`. Example: 99.00.
            setup_ex_gst (str | Unset):  Example: 99.00.
            setup_gst (str | Unset):  Example: 9.90.
            setup_inc_gst (str | Unset):  Example: 108.90.
            rate (str | Unset): The recurring price without GST. Deprecated: read `rateExGst`. Example: 49.95.
            rate_ex_gst (str | Unset): The recurring price without GST. On a tiered product, the first tier's price; `tiers`
                has the rest. Example: 49.95.
            rate_gst (str | Unset):  Example: 5.00.
            rate_inc_gst (str | Unset):  Example: 54.95.
            increment (str | Unset): The Billing Interval/Period for the Product/Service
            currency (str | Unset):  Example: AUD.
            tiers (list[PricingItemTiersItem] | Unset): Volume tiers, lowest first. Empty for a flat price.
            held_quantity (int | None | Unset): How many you hold now, on a tiered product; null otherwise.
            current_tier (int | None | Unset): The tier `heldQuantity` sits in, counting from 1; null for a flat price.
     """

    display_name: str | Unset = UNSET
    setup: str | Unset = UNSET
    setup_ex_gst: str | Unset = UNSET
    setup_gst: str | Unset = UNSET
    setup_inc_gst: str | Unset = UNSET
    rate: str | Unset = UNSET
    rate_ex_gst: str | Unset = UNSET
    rate_gst: str | Unset = UNSET
    rate_inc_gst: str | Unset = UNSET
    increment: str | Unset = UNSET
    currency: str | Unset = UNSET
    tiers: list[PricingItemTiersItem] | Unset = UNSET
    held_quantity: int | None | Unset = UNSET
    current_tier: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pricing_item_tiers_item import PricingItemTiersItem # noqa: PLC0415
        display_name = self.display_name

        setup = self.setup

        setup_ex_gst = self.setup_ex_gst

        setup_gst = self.setup_gst

        setup_inc_gst = self.setup_inc_gst

        rate = self.rate

        rate_ex_gst = self.rate_ex_gst

        rate_gst = self.rate_gst

        rate_inc_gst = self.rate_inc_gst

        increment = self.increment

        currency = self.currency

        tiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tiers, Unset):
            tiers = []
            for tiers_item_data in self.tiers:
                tiers_item = tiers_item_data.to_dict()
                tiers.append(tiers_item)



        held_quantity: int | None | Unset
        if isinstance(self.held_quantity, Unset):
            held_quantity = UNSET
        else:
            held_quantity = self.held_quantity

        current_tier: int | None | Unset
        if isinstance(self.current_tier, Unset):
            current_tier = UNSET
        else:
            current_tier = self.current_tier


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if setup is not UNSET:
            field_dict["setup"] = setup
        if setup_ex_gst is not UNSET:
            field_dict["setupExGst"] = setup_ex_gst
        if setup_gst is not UNSET:
            field_dict["setupGst"] = setup_gst
        if setup_inc_gst is not UNSET:
            field_dict["setupIncGst"] = setup_inc_gst
        if rate is not UNSET:
            field_dict["rate"] = rate
        if rate_ex_gst is not UNSET:
            field_dict["rateExGst"] = rate_ex_gst
        if rate_gst is not UNSET:
            field_dict["rateGst"] = rate_gst
        if rate_inc_gst is not UNSET:
            field_dict["rateIncGst"] = rate_inc_gst
        if increment is not UNSET:
            field_dict["increment"] = increment
        if currency is not UNSET:
            field_dict["currency"] = currency
        if tiers is not UNSET:
            field_dict["tiers"] = tiers
        if held_quantity is not UNSET:
            field_dict["heldQuantity"] = held_quantity
        if current_tier is not UNSET:
            field_dict["currentTier"] = current_tier

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_item_tiers_item import PricingItemTiersItem # noqa: PLC0415
        d = dict(src_dict)
        display_name = d.pop("displayName", UNSET)

        setup = d.pop("setup", UNSET)

        setup_ex_gst = d.pop("setupExGst", UNSET)

        setup_gst = d.pop("setupGst", UNSET)

        setup_inc_gst = d.pop("setupIncGst", UNSET)

        rate = d.pop("rate", UNSET)

        rate_ex_gst = d.pop("rateExGst", UNSET)

        rate_gst = d.pop("rateGst", UNSET)

        rate_inc_gst = d.pop("rateIncGst", UNSET)

        increment = d.pop("increment", UNSET)

        currency = d.pop("currency", UNSET)

        _tiers = d.pop("tiers", UNSET)
        tiers: list[PricingItemTiersItem] | Unset = UNSET
        if _tiers is not UNSET:
            tiers = []
            for tiers_item_data in _tiers:
                tiers_item = PricingItemTiersItem.from_dict(tiers_item_data)



                tiers.append(tiers_item)


        def _parse_held_quantity(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        held_quantity = _parse_held_quantity(d.pop("heldQuantity", UNSET))


        def _parse_current_tier(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        current_tier = _parse_current_tier(d.pop("currentTier", UNSET))


        pricing_item = cls(
            display_name=display_name,
            setup=setup,
            setup_ex_gst=setup_ex_gst,
            setup_gst=setup_gst,
            setup_inc_gst=setup_inc_gst,
            rate=rate,
            rate_ex_gst=rate_ex_gst,
            rate_gst=rate_gst,
            rate_inc_gst=rate_inc_gst,
            increment=increment,
            currency=currency,
            tiers=tiers,
            held_quantity=held_quantity,
            current_tier=current_tier,
        )


        pricing_item.additional_properties = d
        return pricing_item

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
