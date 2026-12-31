from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_account_response_200_result_features_order_checks_outstanding_item import check_get_account_response_200_result_features_order_checks_outstanding_item
from ..models.get_account_response_200_result_features_order_checks_outstanding_item import GetAccountResponse200ResultFeaturesOrderChecksOutstandingItem
from ..models.get_account_response_200_result_features_orders_held_reason_type_1 import check_get_account_response_200_result_features_orders_held_reason_type_1
from ..models.get_account_response_200_result_features_orders_held_reason_type_1 import GetAccountResponse200ResultFeaturesOrdersHeldReasonType1
from ..models.get_account_response_200_result_features_orders_held_reason_type_2_type_1 import check_get_account_response_200_result_features_orders_held_reason_type_2_type_1
from ..models.get_account_response_200_result_features_orders_held_reason_type_2_type_1 import GetAccountResponse200ResultFeaturesOrdersHeldReasonType2Type1
from ..models.get_account_response_200_result_features_orders_held_reason_type_3_type_1 import check_get_account_response_200_result_features_orders_held_reason_type_3_type_1
from ..models.get_account_response_200_result_features_orders_held_reason_type_3_type_1 import GetAccountResponse200ResultFeaturesOrdersHeldReasonType3Type1
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_account_response_200_result_features_orderable import GetAccountResponse200ResultFeaturesOrderable





T = TypeVar("T", bound="GetAccountResponse200ResultFeatures")



@_attrs_define
class GetAccountResponse200ResultFeatures:
    """ What your account may order and use. You can tell from this whether a call would be refused. We accept an order only
    when its product is `true` in `orderable`, `orderChecksOutstanding` is empty and `ordersHeld` is false. Otherwise
    every order answers 403.

        Attributes:
            orderable (GetAccountResponse200ResultFeaturesOrderable | Unset): Each product and whether your account may
                order it. A product that is `false` answers 403 on its order routes. Your account manager can enable it. A voice
                product that needs numbers is `false` while numbers are.
            order_checks_outstanding (list[GetAccountResponse200ResultFeaturesOrderChecksOutstandingItem] | Unset): The
                onboarding checks still to pass before your account may order anything. Empty when every check has passed or
                been waived.
            orders_held (bool | Unset): True while every order is refused because your account is on hold. The hold is on
                your outbound calls, or it is a suspension. `ordersHeldReason` says which. Contact support to have a hold
                reviewed.
            orders_held_reason (GetAccountResponse200ResultFeaturesOrdersHeldReasonType1 |
                GetAccountResponse200ResultFeaturesOrdersHeldReasonType2Type1 |
                GetAccountResponse200ResultFeaturesOrdersHeldReasonType3Type1 | None | Unset): Why orders are held, or null when
                they are not. `spend_velocity` means call spend rose unusually fast. `calling_pattern` means an unusual calling
                pattern. `account_security` means someone else may have access to your account, and we will call a contact you
                have on file. `credit` means you are over your credit limit. `suspended` means the account is suspended.
            number_types (list[str] | Unset): The number types a number order takes. They are the `type` of [Search
                Available Numbers](#tag/Numbers/operation/search_available_numbers). Empty while numbers are not orderable.
            retail_billing (bool | Unset): Your account bills its own end users. While false, the `retail:*` and `retail-
                cases:*` routes answer 404.
            end_user_portal (bool | Unset): Your end users have their own portal on your hostname.
            fax (bool | Unset): Fax to email and email to fax are offered.
            invoice_disputes (bool | Unset): Invoice disputes are offered, on our invoices and on your end users' bills.
     """

    orderable: GetAccountResponse200ResultFeaturesOrderable | Unset = UNSET
    order_checks_outstanding: list[GetAccountResponse200ResultFeaturesOrderChecksOutstandingItem] | Unset = UNSET
    orders_held: bool | Unset = UNSET
    orders_held_reason: GetAccountResponse200ResultFeaturesOrdersHeldReasonType1 | GetAccountResponse200ResultFeaturesOrdersHeldReasonType2Type1 | GetAccountResponse200ResultFeaturesOrdersHeldReasonType3Type1 | None | Unset = UNSET
    number_types: list[str] | Unset = UNSET
    retail_billing: bool | Unset = UNSET
    end_user_portal: bool | Unset = UNSET
    fax: bool | Unset = UNSET
    invoice_disputes: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_account_response_200_result_features_orderable import GetAccountResponse200ResultFeaturesOrderable # noqa: PLC0415
        orderable: dict[str, Any] | Unset = UNSET
        if not isinstance(self.orderable, Unset):
            orderable = self.orderable.to_dict()

        order_checks_outstanding: list[str] | Unset = UNSET
        if not isinstance(self.order_checks_outstanding, Unset):
            order_checks_outstanding = []
            for order_checks_outstanding_item_data in self.order_checks_outstanding:
                order_checks_outstanding_item: str = order_checks_outstanding_item_data
                order_checks_outstanding.append(order_checks_outstanding_item)



        orders_held = self.orders_held

        orders_held_reason: None | str | Unset
        if isinstance(self.orders_held_reason, Unset):
            orders_held_reason = UNSET
        elif isinstance(self.orders_held_reason, str):
            orders_held_reason = self.orders_held_reason
        elif isinstance(self.orders_held_reason, str):
            orders_held_reason = self.orders_held_reason
        elif isinstance(self.orders_held_reason, str):
            orders_held_reason = self.orders_held_reason
        else:
            orders_held_reason = self.orders_held_reason

        number_types: list[str] | Unset = UNSET
        if not isinstance(self.number_types, Unset):
            number_types = self.number_types



        retail_billing = self.retail_billing

        end_user_portal = self.end_user_portal

        fax = self.fax

        invoice_disputes = self.invoice_disputes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if orderable is not UNSET:
            field_dict["orderable"] = orderable
        if order_checks_outstanding is not UNSET:
            field_dict["orderChecksOutstanding"] = order_checks_outstanding
        if orders_held is not UNSET:
            field_dict["ordersHeld"] = orders_held
        if orders_held_reason is not UNSET:
            field_dict["ordersHeldReason"] = orders_held_reason
        if number_types is not UNSET:
            field_dict["numberTypes"] = number_types
        if retail_billing is not UNSET:
            field_dict["retailBilling"] = retail_billing
        if end_user_portal is not UNSET:
            field_dict["endUserPortal"] = end_user_portal
        if fax is not UNSET:
            field_dict["fax"] = fax
        if invoice_disputes is not UNSET:
            field_dict["invoiceDisputes"] = invoice_disputes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_response_200_result_features_orderable import GetAccountResponse200ResultFeaturesOrderable # noqa: PLC0415
        d = dict(src_dict)
        _orderable = d.pop("orderable", UNSET)
        orderable: GetAccountResponse200ResultFeaturesOrderable | Unset
        if isinstance(_orderable,  Unset):
            orderable = UNSET
        else:
            orderable = GetAccountResponse200ResultFeaturesOrderable.from_dict(_orderable)




        _order_checks_outstanding = d.pop("orderChecksOutstanding", UNSET)
        order_checks_outstanding: list[GetAccountResponse200ResultFeaturesOrderChecksOutstandingItem] | Unset = UNSET
        if _order_checks_outstanding is not UNSET:
            order_checks_outstanding = []
            for order_checks_outstanding_item_data in _order_checks_outstanding:
                order_checks_outstanding_item = check_get_account_response_200_result_features_order_checks_outstanding_item(order_checks_outstanding_item_data)



                order_checks_outstanding.append(order_checks_outstanding_item)


        orders_held = d.pop("ordersHeld", UNSET)

        def _parse_orders_held_reason(data: object) -> GetAccountResponse200ResultFeaturesOrdersHeldReasonType1 | GetAccountResponse200ResultFeaturesOrdersHeldReasonType2Type1 | GetAccountResponse200ResultFeaturesOrdersHeldReasonType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                orders_held_reason_type_1 = check_get_account_response_200_result_features_orders_held_reason_type_1(data)



                return orders_held_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                orders_held_reason_type_2_type_1 = check_get_account_response_200_result_features_orders_held_reason_type_2_type_1(data)



                return orders_held_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                orders_held_reason_type_3_type_1 = check_get_account_response_200_result_features_orders_held_reason_type_3_type_1(data)



                return orders_held_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetAccountResponse200ResultFeaturesOrdersHeldReasonType1 | GetAccountResponse200ResultFeaturesOrdersHeldReasonType2Type1 | GetAccountResponse200ResultFeaturesOrdersHeldReasonType3Type1 | None | Unset, data)

        orders_held_reason = _parse_orders_held_reason(d.pop("ordersHeldReason", UNSET))


        number_types = cast(list[str], d.pop("numberTypes", UNSET))


        retail_billing = d.pop("retailBilling", UNSET)

        end_user_portal = d.pop("endUserPortal", UNSET)

        fax = d.pop("fax", UNSET)

        invoice_disputes = d.pop("invoiceDisputes", UNSET)

        get_account_response_200_result_features = cls(
            orderable=orderable,
            order_checks_outstanding=order_checks_outstanding,
            orders_held=orders_held,
            orders_held_reason=orders_held_reason,
            number_types=number_types,
            retail_billing=retail_billing,
            end_user_portal=end_user_portal,
            fax=fax,
            invoice_disputes=invoice_disputes,
        )


        get_account_response_200_result_features.additional_properties = d
        return get_account_response_200_result_features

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
