from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_retail_plan_body_margin_type_0_type_type_1 import check_create_retail_plan_body_margin_type_0_type_type_1
from ..models.create_retail_plan_body_margin_type_0_type_type_1 import CreateRetailPlanBodyMarginType0TypeType1
from ..models.create_retail_plan_body_margin_type_0_type_type_2_type_1 import check_create_retail_plan_body_margin_type_0_type_type_2_type_1
from ..models.create_retail_plan_body_margin_type_0_type_type_2_type_1 import CreateRetailPlanBodyMarginType0TypeType2Type1
from ..models.create_retail_plan_body_margin_type_0_type_type_3_type_1 import check_create_retail_plan_body_margin_type_0_type_type_3_type_1
from ..models.create_retail_plan_body_margin_type_0_type_type_3_type_1 import CreateRetailPlanBodyMarginType0TypeType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateRetailPlanBodyMarginType0")



@_attrs_define
class CreateRetailPlanBodyMarginType0:
    """ The margin over the base card. Send it with `margin` mode only. `value` is then required.

        Attributes:
            type_ (CreateRetailPlanBodyMarginType0TypeType1 | CreateRetailPlanBodyMarginType0TypeType2Type1 |
                CreateRetailPlanBodyMarginType0TypeType3Type1 | None | Unset): `percent` marks the per-minute rate and the
                connection fee up by `value` per cent. `fixed` adds `value` dollars to the per-minute rate. Default: 'percent'.
            value (float | None | str | Unset): Per cent for `percent`. Dollars per minute, ex-GST, for `fixed`. Up to 6
                decimal places. Example: 25.
            rounding_step (float | None | str | Unset): Sell rates round up to this step, in dollars, at most 5 decimal
                places. Defaults to `0.00001`. Example: 0.001.
            min_margin (float | None | str | Unset): The least the per-minute sell rate is above the buy rate, in dollars
                ex-GST, applied after the markup. Example: 0.001.
     """

    type_: CreateRetailPlanBodyMarginType0TypeType1 | CreateRetailPlanBodyMarginType0TypeType2Type1 | CreateRetailPlanBodyMarginType0TypeType3Type1 | None | Unset = 'percent'
    value: float | None | str | Unset = UNSET
    rounding_step: float | None | str | Unset = UNSET
    min_margin: float | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, str):
            type_ = self.type_
        elif isinstance(self.type_, str):
            type_ = self.type_
        elif isinstance(self.type_, str):
            type_ = self.type_
        else:
            type_ = self.type_

        value: float | None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        rounding_step: float | None | str | Unset
        if isinstance(self.rounding_step, Unset):
            rounding_step = UNSET
        else:
            rounding_step = self.rounding_step

        min_margin: float | None | str | Unset
        if isinstance(self.min_margin, Unset):
            min_margin = UNSET
        else:
            min_margin = self.min_margin


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if value is not UNSET:
            field_dict["value"] = value
        if rounding_step is not UNSET:
            field_dict["roundingStep"] = rounding_step
        if min_margin is not UNSET:
            field_dict["minMargin"] = min_margin

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_type_(data: object) -> CreateRetailPlanBodyMarginType0TypeType1 | CreateRetailPlanBodyMarginType0TypeType2Type1 | CreateRetailPlanBodyMarginType0TypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_1 = check_create_retail_plan_body_margin_type_0_type_type_1(data)



                return type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_2_type_1 = check_create_retail_plan_body_margin_type_0_type_type_2_type_1(data)



                return type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_3_type_1 = check_create_retail_plan_body_margin_type_0_type_type_3_type_1(data)



                return type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateRetailPlanBodyMarginType0TypeType1 | CreateRetailPlanBodyMarginType0TypeType2Type1 | CreateRetailPlanBodyMarginType0TypeType3Type1 | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_value(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))


        def _parse_rounding_step(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        rounding_step = _parse_rounding_step(d.pop("roundingStep", UNSET))


        def _parse_min_margin(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        min_margin = _parse_min_margin(d.pop("minMargin", UNSET))


        create_retail_plan_body_margin_type_0 = cls(
            type_=type_,
            value=value,
            rounding_step=rounding_step,
            min_margin=min_margin,
        )


        create_retail_plan_body_margin_type_0.additional_properties = d
        return create_retail_plan_body_margin_type_0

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
