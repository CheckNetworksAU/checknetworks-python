from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.data_service_qualification_available_plans_item_discount_type_1 import DataServiceQualificationAvailablePlansItemDiscountType1





T = TypeVar("T", bound="DataServiceQualificationAvailablePlansItem")



@_attrs_define
class DataServiceQualificationAvailablePlansItem:
    """ 
        Attributes:
            sku (str): The plan's SKU. Send it as `bandwidthProductSku` on an order. Example: NBN-BW-TC4-L2-100_20-FTP.
            name (str):  Example: 100/20 Mbps.
            download_mbps (int | None): The plan's advertised download speed in Mbps, from the product it sells as. Null
                when `productSku` is null. Example: 100.
            upload_mbps (int | None): The plan's advertised upload speed in Mbps, from the product it sells as. Null when
                `productSku` is null. Example: 20.
            product_sku (None | str): The product the plan sells as. Your price for it is the row with this `productSku` on
                `GET /account/pricing`. Null for a plan we have not yet linked to a product. Example: NBN_ONNET_RES_HOME_FAST.
            currency (str | Unset): Only with `billing:read`. Example: AUD.
            monthly_ex_gst (None | str | Unset): The monthly price without GST. Only with `billing:read`. Null when none of
                your price books prices the plan, or `productSku` is null. Example: 49.95.
            monthly_gst (None | str | Unset): Only with `billing:read`. Example: 5.00.
            monthly_inc_gst (None | str | Unset): Only with `billing:read`. Example: 54.95.
            setup_ex_gst (None | str | Unset): The setup fee without GST. Only with `billing:read`. Null when the plan is
                not priced. Example: 0.00.
            setup_gst (None | str | Unset): Only with `billing:read`. Example: 0.00.
            setup_inc_gst (None | str | Unset): Only with `billing:read`. Example: 0.00.
            term_months (int | None | Unset): The minimum contract term in months, or null when the plan has none. Only with
                `billing:read`. Example: 12.
            discount (DataServiceQualificationAvailablePlansItemDiscountType1 | None | Unset): The promotion your bill would
                apply to a service of this plan starting today, on the monthly price and on the setup fee. Each is the price you
                would pay with it, beside its name and its last day. The full price above is what the invoice charges; the
                saving shows as its own line. Only with `billing:read`. Null when no promotion applies or the plan is not
                priced.
     """

    sku: str
    name: str
    download_mbps: int | None
    upload_mbps: int | None
    product_sku: None | str
    currency: str | Unset = UNSET
    monthly_ex_gst: None | str | Unset = UNSET
    monthly_gst: None | str | Unset = UNSET
    monthly_inc_gst: None | str | Unset = UNSET
    setup_ex_gst: None | str | Unset = UNSET
    setup_gst: None | str | Unset = UNSET
    setup_inc_gst: None | str | Unset = UNSET
    term_months: int | None | Unset = UNSET
    discount: DataServiceQualificationAvailablePlansItemDiscountType1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_qualification_available_plans_item_discount_type_1 import DataServiceQualificationAvailablePlansItemDiscountType1 # noqa: PLC0415
        sku = self.sku

        name = self.name

        download_mbps: int | None
        download_mbps = self.download_mbps

        upload_mbps: int | None
        upload_mbps = self.upload_mbps

        product_sku: None | str
        product_sku = self.product_sku

        currency = self.currency

        monthly_ex_gst: None | str | Unset
        if isinstance(self.monthly_ex_gst, Unset):
            monthly_ex_gst = UNSET
        else:
            monthly_ex_gst = self.monthly_ex_gst

        monthly_gst: None | str | Unset
        if isinstance(self.monthly_gst, Unset):
            monthly_gst = UNSET
        else:
            monthly_gst = self.monthly_gst

        monthly_inc_gst: None | str | Unset
        if isinstance(self.monthly_inc_gst, Unset):
            monthly_inc_gst = UNSET
        else:
            monthly_inc_gst = self.monthly_inc_gst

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

        term_months: int | None | Unset
        if isinstance(self.term_months, Unset):
            term_months = UNSET
        else:
            term_months = self.term_months

        discount: dict[str, Any] | None | Unset
        if isinstance(self.discount, Unset):
            discount = UNSET
        elif isinstance(self.discount, DataServiceQualificationAvailablePlansItemDiscountType1):
            discount = self.discount.to_dict()
        else:
            discount = self.discount


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sku": sku,
            "name": name,
            "downloadMbps": download_mbps,
            "uploadMbps": upload_mbps,
            "productSku": product_sku,
        })
        if currency is not UNSET:
            field_dict["currency"] = currency
        if monthly_ex_gst is not UNSET:
            field_dict["monthlyExGst"] = monthly_ex_gst
        if monthly_gst is not UNSET:
            field_dict["monthlyGst"] = monthly_gst
        if monthly_inc_gst is not UNSET:
            field_dict["monthlyIncGst"] = monthly_inc_gst
        if setup_ex_gst is not UNSET:
            field_dict["setupExGst"] = setup_ex_gst
        if setup_gst is not UNSET:
            field_dict["setupGst"] = setup_gst
        if setup_inc_gst is not UNSET:
            field_dict["setupIncGst"] = setup_inc_gst
        if term_months is not UNSET:
            field_dict["termMonths"] = term_months
        if discount is not UNSET:
            field_dict["discount"] = discount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_qualification_available_plans_item_discount_type_1 import DataServiceQualificationAvailablePlansItemDiscountType1 # noqa: PLC0415
        d = dict(src_dict)
        sku = d.pop("sku")

        name = d.pop("name")

        def _parse_download_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        download_mbps = _parse_download_mbps(d.pop("downloadMbps"))


        def _parse_upload_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        upload_mbps = _parse_upload_mbps(d.pop("uploadMbps"))


        def _parse_product_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product_sku = _parse_product_sku(d.pop("productSku"))


        currency = d.pop("currency", UNSET)

        def _parse_monthly_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        monthly_ex_gst = _parse_monthly_ex_gst(d.pop("monthlyExGst", UNSET))


        def _parse_monthly_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        monthly_gst = _parse_monthly_gst(d.pop("monthlyGst", UNSET))


        def _parse_monthly_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        monthly_inc_gst = _parse_monthly_inc_gst(d.pop("monthlyIncGst", UNSET))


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


        def _parse_term_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        term_months = _parse_term_months(d.pop("termMonths", UNSET))


        def _parse_discount(data: object) -> DataServiceQualificationAvailablePlansItemDiscountType1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                discount_type_1 = DataServiceQualificationAvailablePlansItemDiscountType1.from_dict(data)



                return discount_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceQualificationAvailablePlansItemDiscountType1 | None | Unset, data)

        discount = _parse_discount(d.pop("discount", UNSET))


        data_service_qualification_available_plans_item = cls(
            sku=sku,
            name=name,
            download_mbps=download_mbps,
            upload_mbps=upload_mbps,
            product_sku=product_sku,
            currency=currency,
            monthly_ex_gst=monthly_ex_gst,
            monthly_gst=monthly_gst,
            monthly_inc_gst=monthly_inc_gst,
            setup_ex_gst=setup_ex_gst,
            setup_gst=setup_gst,
            setup_inc_gst=setup_inc_gst,
            term_months=term_months,
            discount=discount,
        )


        data_service_qualification_available_plans_item.additional_properties = d
        return data_service_qualification_available_plans_item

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
