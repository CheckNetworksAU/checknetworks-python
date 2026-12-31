from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.managed_router import ManagedRouter
  from ..models.managed_router_model import ManagedRouterModel





T = TypeVar("T", bound="GetDataServiceRouterResponse200Result")



@_attrs_define
class GetDataServiceRouterResponse200Result:
    """ 
        Attributes:
            service_id (str):  Example: PRI000123456789.
            router (ManagedRouter | None):
            offered (bool): Whether a managed router can be added now. False once the service has one.
            not_offered_reason (None | str): Why one can't be added. Null when it can, or when the service has one.
            models (list[ManagedRouterModel]): The routers we manage.
            monthly_price_ex_gst (None | str): Null while managed routers have no price. Example: 5.00.
            monthly_price_gst (None | str):  Example: 0.50.
            monthly_price_inc_gst (None | str):  Example: 5.50.
            currency (str):  Example: AUD.
     """

    service_id: str
    router: ManagedRouter | None
    offered: bool
    not_offered_reason: None | str
    models: list[ManagedRouterModel]
    monthly_price_ex_gst: None | str
    monthly_price_gst: None | str
    monthly_price_inc_gst: None | str
    currency: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.managed_router import ManagedRouter # noqa: PLC0415
        from ..models.managed_router_model import ManagedRouterModel # noqa: PLC0415
        service_id = self.service_id

        router: dict[str, Any] | None
        if isinstance(self.router, ManagedRouter):
            router = self.router.to_dict()
        else:
            router = self.router

        offered = self.offered

        not_offered_reason: None | str
        not_offered_reason = self.not_offered_reason

        models = []
        for models_item_data in self.models:
            models_item = models_item_data.to_dict()
            models.append(models_item)



        monthly_price_ex_gst: None | str
        monthly_price_ex_gst = self.monthly_price_ex_gst

        monthly_price_gst: None | str
        monthly_price_gst = self.monthly_price_gst

        monthly_price_inc_gst: None | str
        monthly_price_inc_gst = self.monthly_price_inc_gst

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "router": router,
            "offered": offered,
            "notOfferedReason": not_offered_reason,
            "models": models,
            "monthlyPriceExGst": monthly_price_ex_gst,
            "monthlyPriceGst": monthly_price_gst,
            "monthlyPriceIncGst": monthly_price_inc_gst,
            "currency": currency,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.managed_router import ManagedRouter # noqa: PLC0415
        from ..models.managed_router_model import ManagedRouterModel # noqa: PLC0415
        d = dict(src_dict)
        service_id = d.pop("serviceId")

        def _parse_router(data: object) -> ManagedRouter | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                router_type_0 = ManagedRouter.from_dict(data)



                return router_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ManagedRouter | None, data)

        router = _parse_router(d.pop("router"))


        offered = d.pop("offered")

        def _parse_not_offered_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        not_offered_reason = _parse_not_offered_reason(d.pop("notOfferedReason"))


        models = []
        _models = d.pop("models")
        for models_item_data in (_models):
            models_item = ManagedRouterModel.from_dict(models_item_data)



            models.append(models_item)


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


        currency = d.pop("currency")

        get_data_service_router_response_200_result = cls(
            service_id=service_id,
            router=router,
            offered=offered,
            not_offered_reason=not_offered_reason,
            models=models,
            monthly_price_ex_gst=monthly_price_ex_gst,
            monthly_price_gst=monthly_price_gst,
            monthly_price_inc_gst=monthly_price_inc_gst,
            currency=currency,
        )


        get_data_service_router_response_200_result.additional_properties = d
        return get_data_service_router_response_200_result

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
