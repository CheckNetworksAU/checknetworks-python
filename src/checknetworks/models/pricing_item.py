from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pricing_item_billing_interval import check_pricing_item_billing_interval
from ..models.pricing_item_billing_interval import PricingItemBillingInterval
from ..models.pricing_item_charged_per_type_1 import check_pricing_item_charged_per_type_1
from ..models.pricing_item_charged_per_type_1 import PricingItemChargedPerType1
from ..models.pricing_item_charged_per_type_2_type_1 import check_pricing_item_charged_per_type_2_type_1
from ..models.pricing_item_charged_per_type_2_type_1 import PricingItemChargedPerType2Type1
from ..models.pricing_item_charged_per_type_3_type_1 import check_pricing_item_charged_per_type_3_type_1
from ..models.pricing_item_charged_per_type_3_type_1 import PricingItemChargedPerType3Type1
from ..models.pricing_item_family import check_pricing_item_family
from ..models.pricing_item_family import PricingItemFamily
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.pricing_item_order_type_0 import PricingItemOrderType0
  from ..models.pricing_item_tiers_item import PricingItemTiersItem





T = TypeVar("T", bound="PricingItem")



@_attrs_define
class PricingItem:
    """ One product at the price you pay us, as the portal's Pricing page shows it, with any volume tiers and the tier your
    current quantity sits in. Each row also says what the product is (`family`), how it is charged (`billingInterval`,
    `chargedPer`, `termMonths`) and how to order it (`order`), so you can build your own product list from it.

    Two kinds of row have no price, and every money field on them is null. A price-on-application product we have not
    priced for you yet has `priceOnApplication` true: ask us for a quote. The PAYG SIP trunk is priced per call, by
    destination: `GET /account/pricing/call-rates` lists those rates.

        Attributes:
            display_name (str | Unset): The Friendly/Display Name of the Product/Service
            product_sku (str | Unset): The product's code. Each plan `GET /data/sq/{locId}` lists in `availablePlans`, and
                each Residential Line, SIP trunk, fax plan, number, data service, VPN user and colocation service, names the
                product it sells as by the same `productSku`, so join on it to find your price. It does not change when the
                product is renamed. Example: NBN_ONNET_TC4_BUNDLE_50_20.
            family (PricingItemFamily | Unset): What kind of product this is. Group your product list by it: unlike the
                range a row is listed under, it is a fixed list. `number_porting` is a fee to port numbers in, or for a failed
                or reversed port. `fee` is any other one-off fee, such as a number's setup fee or an activation. `calls` is call
                usage. `software` is a licence, or its hosting. `addon` is an extra added to a service, such as a static IP
                address or an enhanced SLA. `other` is a product that fits none of these. Example: nbn.
            setup (None | str | Unset): The upfront price without GST. Deprecated: read `setupExGst`. Example: 99.00.
            setup_ex_gst (None | str | Unset): The upfront price without GST. Null on a row with no price. Example: 99.00.
            setup_gst (None | str | Unset):  Example: 9.90.
            setup_inc_gst (None | str | Unset):  Example: 108.90.
            rate (None | str | Unset): The recurring price without GST. Deprecated: read `rateExGst`. Example: 49.95.
            rate_ex_gst (None | str | Unset): The price without GST, charged as `billingInterval` says. On a tiered product,
                the first tier's price; `tiers` has the rest. Null on a row with no price. Example: 49.95.
            rate_gst (None | str | Unset):  Example: 5.00.
            rate_inc_gst (None | str | Unset):  Example: 54.95.
            increment (str | Unset): How often the price is charged, as display text: Annual, Monthly, Once, Per Minute, Per
                SMS, Per Page or Per Unit. Deprecated: read `billingInterval`.
            billing_interval (PricingItemBillingInterval | Unset): How often, or per what, the price is charged. `monthly`
                and `annual` are recurring, `once` is a one-off fee, and the rest are usage. Example: monthly.
            charged_per (None | PricingItemChargedPerType1 | PricingItemChargedPerType2Type1 |
                PricingItemChargedPerType3Type1 | Unset): What a recurring price is multiplied by on your bill. `service` is
                each one you order: a service, plan, line, rack allocation, licence or add-on. `number` is each number held, as
                number hosting and the fax service charge. `channel` is each channel on an Ultimate SIP trunk. `seat` is each
                user, as a VPN user. Null for usage and one-off products, and for a recurring product charged by a reading or in
                a unit of its own, such as IP transit per Mbps. Example: service.
            term_months (int | None | Unset): The minimum contract term in months, or null when the product has none.
                Example: 36.
            currency (str | Unset):  Example: AUD.
            tiers (list[PricingItemTiersItem] | Unset): Volume tiers, lowest first. Empty for a flat price.
            held_quantity (int | None | Unset): How many you hold now, on a tiered product; null otherwise.
            current_tier (int | None | Unset): The tier `heldQuantity` sits in, counting from 1; null for a flat price.
            price_on_application (bool | Unset): True when we price the product per account and have not priced it for you
                yet, such as a full rack: every money field is null, and we quote it when you ask. False on every other row, the
                PAYG SIP trunk's included.
            order (None | PricingItemOrderType0 | Unset): How to order the product by API, or null when it cannot be:
                Enterprise Ethernet, Ethernet Access, licences, add-ons and fees are ordered through us, and some number types
                are ordered through your account manager. Send `method` to `path` with every field of `body` as it is, plus the
                call's own fields, which its reference lists. The call may still refuse the order, as it would any other.
     """

    display_name: str | Unset = UNSET
    product_sku: str | Unset = UNSET
    family: PricingItemFamily | Unset = UNSET
    setup: None | str | Unset = UNSET
    setup_ex_gst: None | str | Unset = UNSET
    setup_gst: None | str | Unset = UNSET
    setup_inc_gst: None | str | Unset = UNSET
    rate: None | str | Unset = UNSET
    rate_ex_gst: None | str | Unset = UNSET
    rate_gst: None | str | Unset = UNSET
    rate_inc_gst: None | str | Unset = UNSET
    increment: str | Unset = UNSET
    billing_interval: PricingItemBillingInterval | Unset = UNSET
    charged_per: None | PricingItemChargedPerType1 | PricingItemChargedPerType2Type1 | PricingItemChargedPerType3Type1 | Unset = UNSET
    term_months: int | None | Unset = UNSET
    currency: str | Unset = UNSET
    tiers: list[PricingItemTiersItem] | Unset = UNSET
    held_quantity: int | None | Unset = UNSET
    current_tier: int | None | Unset = UNSET
    price_on_application: bool | Unset = UNSET
    order: None | PricingItemOrderType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.pricing_item_order_type_0 import PricingItemOrderType0 # noqa: PLC0415
        from ..models.pricing_item_tiers_item import PricingItemTiersItem # noqa: PLC0415
        display_name = self.display_name

        product_sku = self.product_sku

        family: str | Unset = UNSET
        if not isinstance(self.family, Unset):
            family = self.family


        setup: None | str | Unset
        if isinstance(self.setup, Unset):
            setup = UNSET
        else:
            setup = self.setup

        setup_ex_gst: None | str | Unset
        if isinstance(self.setup_ex_gst, Unset):
            setup_ex_gst = UNSET
        else:
            setup_ex_gst = self.setup_ex_gst

        setup_gst: None | str | Unset
        if isinstance(self.setup_gst, Unset):
            setup_gst = UNSET
        else:
            setup_gst = self.setup_gst

        setup_inc_gst: None | str | Unset
        if isinstance(self.setup_inc_gst, Unset):
            setup_inc_gst = UNSET
        else:
            setup_inc_gst = self.setup_inc_gst

        rate: None | str | Unset
        if isinstance(self.rate, Unset):
            rate = UNSET
        else:
            rate = self.rate

        rate_ex_gst: None | str | Unset
        if isinstance(self.rate_ex_gst, Unset):
            rate_ex_gst = UNSET
        else:
            rate_ex_gst = self.rate_ex_gst

        rate_gst: None | str | Unset
        if isinstance(self.rate_gst, Unset):
            rate_gst = UNSET
        else:
            rate_gst = self.rate_gst

        rate_inc_gst: None | str | Unset
        if isinstance(self.rate_inc_gst, Unset):
            rate_inc_gst = UNSET
        else:
            rate_inc_gst = self.rate_inc_gst

        increment = self.increment

        billing_interval: str | Unset = UNSET
        if not isinstance(self.billing_interval, Unset):
            billing_interval = self.billing_interval


        charged_per: None | str | Unset
        if isinstance(self.charged_per, Unset):
            charged_per = UNSET
        elif isinstance(self.charged_per, str):
            charged_per = self.charged_per
        elif isinstance(self.charged_per, str):
            charged_per = self.charged_per
        elif isinstance(self.charged_per, str):
            charged_per = self.charged_per
        else:
            charged_per = self.charged_per

        term_months: int | None | Unset
        if isinstance(self.term_months, Unset):
            term_months = UNSET
        else:
            term_months = self.term_months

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

        price_on_application = self.price_on_application

        order: dict[str, Any] | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        elif isinstance(self.order, PricingItemOrderType0):
            order = self.order.to_dict()
        else:
            order = self.order


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if family is not UNSET:
            field_dict["family"] = family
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
        if billing_interval is not UNSET:
            field_dict["billingInterval"] = billing_interval
        if charged_per is not UNSET:
            field_dict["chargedPer"] = charged_per
        if term_months is not UNSET:
            field_dict["termMonths"] = term_months
        if currency is not UNSET:
            field_dict["currency"] = currency
        if tiers is not UNSET:
            field_dict["tiers"] = tiers
        if held_quantity is not UNSET:
            field_dict["heldQuantity"] = held_quantity
        if current_tier is not UNSET:
            field_dict["currentTier"] = current_tier
        if price_on_application is not UNSET:
            field_dict["priceOnApplication"] = price_on_application
        if order is not UNSET:
            field_dict["order"] = order

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_item_order_type_0 import PricingItemOrderType0 # noqa: PLC0415
        from ..models.pricing_item_tiers_item import PricingItemTiersItem # noqa: PLC0415
        d = dict(src_dict)
        display_name = d.pop("displayName", UNSET)

        product_sku = d.pop("productSku", UNSET)

        _family = d.pop("family", UNSET)
        family: PricingItemFamily | Unset
        if isinstance(_family,  Unset):
            family = UNSET
        else:
            family = check_pricing_item_family(_family)




        def _parse_setup(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        setup = _parse_setup(d.pop("setup", UNSET))


        def _parse_setup_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        setup_ex_gst = _parse_setup_ex_gst(d.pop("setupExGst", UNSET))


        def _parse_setup_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        setup_gst = _parse_setup_gst(d.pop("setupGst", UNSET))


        def _parse_setup_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        setup_inc_gst = _parse_setup_inc_gst(d.pop("setupIncGst", UNSET))


        def _parse_rate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate = _parse_rate(d.pop("rate", UNSET))


        def _parse_rate_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_ex_gst = _parse_rate_ex_gst(d.pop("rateExGst", UNSET))


        def _parse_rate_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_gst = _parse_rate_gst(d.pop("rateGst", UNSET))


        def _parse_rate_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        rate_inc_gst = _parse_rate_inc_gst(d.pop("rateIncGst", UNSET))


        increment = d.pop("increment", UNSET)

        _billing_interval = d.pop("billingInterval", UNSET)
        billing_interval: PricingItemBillingInterval | Unset
        if isinstance(_billing_interval,  Unset):
            billing_interval = UNSET
        else:
            billing_interval = check_pricing_item_billing_interval(_billing_interval)




        def _parse_charged_per(data: object) -> None | PricingItemChargedPerType1 | PricingItemChargedPerType2Type1 | PricingItemChargedPerType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                charged_per_type_1 = check_pricing_item_charged_per_type_1(data)



                return charged_per_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                charged_per_type_2_type_1 = check_pricing_item_charged_per_type_2_type_1(data)



                return charged_per_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                charged_per_type_3_type_1 = check_pricing_item_charged_per_type_3_type_1(data)



                return charged_per_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PricingItemChargedPerType1 | PricingItemChargedPerType2Type1 | PricingItemChargedPerType3Type1 | Unset, data)

        charged_per = _parse_charged_per(d.pop("chargedPer", UNSET))


        def _parse_term_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        term_months = _parse_term_months(d.pop("termMonths", UNSET))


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


        price_on_application = d.pop("priceOnApplication", UNSET)

        def _parse_order(data: object) -> None | PricingItemOrderType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                order_type_0 = PricingItemOrderType0.from_dict(data)



                return order_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PricingItemOrderType0 | Unset, data)

        order = _parse_order(d.pop("order", UNSET))


        pricing_item = cls(
            display_name=display_name,
            product_sku=product_sku,
            family=family,
            setup=setup,
            setup_ex_gst=setup_ex_gst,
            setup_gst=setup_gst,
            setup_inc_gst=setup_inc_gst,
            rate=rate,
            rate_ex_gst=rate_ex_gst,
            rate_gst=rate_gst,
            rate_inc_gst=rate_inc_gst,
            increment=increment,
            billing_interval=billing_interval,
            charged_per=charged_per,
            term_months=term_months,
            currency=currency,
            tiers=tiers,
            held_quantity=held_quantity,
            current_tier=current_tier,
            price_on_application=price_on_application,
            order=order,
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
