from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.plan_promotion import PlanPromotion





T = TypeVar("T", bound="DataServiceQualificationAvailablePlansItemDiscountType1")



@_attrs_define
class DataServiceQualificationAvailablePlansItemDiscountType1:
    """ 
        Attributes:
            monthly (None | PlanPromotion):
            setup (None | PlanPromotion):
     """

    monthly: None | PlanPromotion
    setup: None | PlanPromotion
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.plan_promotion import PlanPromotion # noqa: PLC0415
        monthly: dict[str, Any] | None
        if isinstance(self.monthly, PlanPromotion):
            monthly = self.monthly.to_dict()
        else:
            monthly = self.monthly

        setup: dict[str, Any] | None
        if isinstance(self.setup, PlanPromotion):
            setup = self.setup.to_dict()
        else:
            setup = self.setup


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "monthly": monthly,
            "setup": setup,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plan_promotion import PlanPromotion # noqa: PLC0415
        d = dict(src_dict)
        def _parse_monthly(data: object) -> None | PlanPromotion:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                monthly_type_1 = PlanPromotion.from_dict(data)



                return monthly_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlanPromotion, data)

        monthly = _parse_monthly(d.pop("monthly"))


        def _parse_setup(data: object) -> None | PlanPromotion:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                setup_type_1 = PlanPromotion.from_dict(data)



                return setup_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlanPromotion, data)

        setup = _parse_setup(d.pop("setup"))


        data_service_qualification_available_plans_item_discount_type_1 = cls(
            monthly=monthly,
            setup=setup,
        )


        data_service_qualification_available_plans_item_discount_type_1.additional_properties = d
        return data_service_qualification_available_plans_item_discount_type_1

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
