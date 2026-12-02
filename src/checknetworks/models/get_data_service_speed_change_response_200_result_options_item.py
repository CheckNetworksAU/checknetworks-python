from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="GetDataServiceSpeedChangeResponse200ResultOptionsItem")



@_attrs_define
class GetDataServiceSpeedChangeResponse200ResultOptionsItem:
    """ 
        Attributes:
            bandwidth_product_sku (str): The value to send to `POST /data/services/{ref}/speed-change`.
            name (str): Our product's name, as the order form shows it.
            priced (bool): False when the service has no plan on its bill to price the change from. The money fields are
                then null.
            monthly_price_ex_gst (None | str):
            monthly_price_gst (None | str):
            monthly_price_inc_gst (None | str):
            current_monthly_price_ex_gst (None | str):
            current_monthly_price_gst (None | str):
            current_monthly_price_inc_gst (None | str):
            monthly_change_ex_gst (None | str): The new price less the current one. Negative for a lower plan. Example:
                -20.00.
            monthly_change_gst (None | str):
            monthly_change_inc_gst (None | str):
            early_termination_charge_ex_gst (None | str): The early termination charge a lower plan inside the term bills
                when the change completes. `0.00` otherwise.
            early_termination_charge_gst (None | str):
            early_termination_charge_inc_gst (None | str):
            is_downgrade (bool | None):
            in_term (bool | None): Whether the service is inside its contract term.
            term_ends_on (datetime.date | None):
     """

    bandwidth_product_sku: str
    name: str
    priced: bool
    monthly_price_ex_gst: None | str
    monthly_price_gst: None | str
    monthly_price_inc_gst: None | str
    current_monthly_price_ex_gst: None | str
    current_monthly_price_gst: None | str
    current_monthly_price_inc_gst: None | str
    monthly_change_ex_gst: None | str
    monthly_change_gst: None | str
    monthly_change_inc_gst: None | str
    early_termination_charge_ex_gst: None | str
    early_termination_charge_gst: None | str
    early_termination_charge_inc_gst: None | str
    is_downgrade: bool | None
    in_term: bool | None
    term_ends_on: datetime.date | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        bandwidth_product_sku = self.bandwidth_product_sku

        name = self.name

        priced = self.priced

        monthly_price_ex_gst: None | str
        monthly_price_ex_gst = self.monthly_price_ex_gst

        monthly_price_gst: None | str
        monthly_price_gst = self.monthly_price_gst

        monthly_price_inc_gst: None | str
        monthly_price_inc_gst = self.monthly_price_inc_gst

        current_monthly_price_ex_gst: None | str
        current_monthly_price_ex_gst = self.current_monthly_price_ex_gst

        current_monthly_price_gst: None | str
        current_monthly_price_gst = self.current_monthly_price_gst

        current_monthly_price_inc_gst: None | str
        current_monthly_price_inc_gst = self.current_monthly_price_inc_gst

        monthly_change_ex_gst: None | str
        monthly_change_ex_gst = self.monthly_change_ex_gst

        monthly_change_gst: None | str
        monthly_change_gst = self.monthly_change_gst

        monthly_change_inc_gst: None | str
        monthly_change_inc_gst = self.monthly_change_inc_gst

        early_termination_charge_ex_gst: None | str
        early_termination_charge_ex_gst = self.early_termination_charge_ex_gst

        early_termination_charge_gst: None | str
        early_termination_charge_gst = self.early_termination_charge_gst

        early_termination_charge_inc_gst: None | str
        early_termination_charge_inc_gst = self.early_termination_charge_inc_gst

        is_downgrade: bool | None
        is_downgrade = self.is_downgrade

        in_term: bool | None
        in_term = self.in_term

        term_ends_on: None | str
        if isinstance(self.term_ends_on, datetime.date):
            term_ends_on = self.term_ends_on.isoformat()
        else:
            term_ends_on = self.term_ends_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "bandwidthProductSku": bandwidth_product_sku,
            "name": name,
            "priced": priced,
            "monthlyPriceExGst": monthly_price_ex_gst,
            "monthlyPriceGst": monthly_price_gst,
            "monthlyPriceIncGst": monthly_price_inc_gst,
            "currentMonthlyPriceExGst": current_monthly_price_ex_gst,
            "currentMonthlyPriceGst": current_monthly_price_gst,
            "currentMonthlyPriceIncGst": current_monthly_price_inc_gst,
            "monthlyChangeExGst": monthly_change_ex_gst,
            "monthlyChangeGst": monthly_change_gst,
            "monthlyChangeIncGst": monthly_change_inc_gst,
            "earlyTerminationChargeExGst": early_termination_charge_ex_gst,
            "earlyTerminationChargeGst": early_termination_charge_gst,
            "earlyTerminationChargeIncGst": early_termination_charge_inc_gst,
            "isDowngrade": is_downgrade,
            "inTerm": in_term,
            "termEndsOn": term_ends_on,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bandwidth_product_sku = d.pop("bandwidthProductSku")

        name = d.pop("name")

        priced = d.pop("priced")

        def _parse_monthly_price_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_price_ex_gst = _parse_monthly_price_ex_gst(d.pop("monthlyPriceExGst"))


        def _parse_monthly_price_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_price_gst = _parse_monthly_price_gst(d.pop("monthlyPriceGst"))


        def _parse_monthly_price_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_price_inc_gst = _parse_monthly_price_inc_gst(d.pop("monthlyPriceIncGst"))


        def _parse_current_monthly_price_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_monthly_price_ex_gst = _parse_current_monthly_price_ex_gst(d.pop("currentMonthlyPriceExGst"))


        def _parse_current_monthly_price_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_monthly_price_gst = _parse_current_monthly_price_gst(d.pop("currentMonthlyPriceGst"))


        def _parse_current_monthly_price_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_monthly_price_inc_gst = _parse_current_monthly_price_inc_gst(d.pop("currentMonthlyPriceIncGst"))


        def _parse_monthly_change_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_change_ex_gst = _parse_monthly_change_ex_gst(d.pop("monthlyChangeExGst"))


        def _parse_monthly_change_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_change_gst = _parse_monthly_change_gst(d.pop("monthlyChangeGst"))


        def _parse_monthly_change_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        monthly_change_inc_gst = _parse_monthly_change_inc_gst(d.pop("monthlyChangeIncGst"))


        def _parse_early_termination_charge_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        early_termination_charge_ex_gst = _parse_early_termination_charge_ex_gst(d.pop("earlyTerminationChargeExGst"))


        def _parse_early_termination_charge_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        early_termination_charge_gst = _parse_early_termination_charge_gst(d.pop("earlyTerminationChargeGst"))


        def _parse_early_termination_charge_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        early_termination_charge_inc_gst = _parse_early_termination_charge_inc_gst(d.pop("earlyTerminationChargeIncGst"))


        def _parse_is_downgrade(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_downgrade = _parse_is_downgrade(d.pop("isDowngrade"))


        def _parse_in_term(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        in_term = _parse_in_term(d.pop("inTerm"))


        def _parse_term_ends_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                term_ends_on_type_0 = datetime.date.fromisoformat(data)



                return term_ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        term_ends_on = _parse_term_ends_on(d.pop("termEndsOn"))


        get_data_service_speed_change_response_200_result_options_item = cls(
            bandwidth_product_sku=bandwidth_product_sku,
            name=name,
            priced=priced,
            monthly_price_ex_gst=monthly_price_ex_gst,
            monthly_price_gst=monthly_price_gst,
            monthly_price_inc_gst=monthly_price_inc_gst,
            current_monthly_price_ex_gst=current_monthly_price_ex_gst,
            current_monthly_price_gst=current_monthly_price_gst,
            current_monthly_price_inc_gst=current_monthly_price_inc_gst,
            monthly_change_ex_gst=monthly_change_ex_gst,
            monthly_change_gst=monthly_change_gst,
            monthly_change_inc_gst=monthly_change_inc_gst,
            early_termination_charge_ex_gst=early_termination_charge_ex_gst,
            early_termination_charge_gst=early_termination_charge_gst,
            early_termination_charge_inc_gst=early_termination_charge_inc_gst,
            is_downgrade=is_downgrade,
            in_term=in_term,
            term_ends_on=term_ends_on,
        )


        get_data_service_speed_change_response_200_result_options_item.additional_properties = d
        return get_data_service_speed_change_response_200_result_options_item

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
