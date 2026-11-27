from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.checkout_blocked_reason import check_checkout_blocked_reason
from ..models.checkout_blocked_reason import CheckoutBlockedReason
from ..models.submit_bundle_response_202_result_orders_item_outcome import check_submit_bundle_response_202_result_orders_item_outcome
from ..models.submit_bundle_response_202_result_orders_item_outcome import SubmitBundleResponse202ResultOrdersItemOutcome
from typing import cast

if TYPE_CHECKING:
  from ..models.draft_order_price import DraftOrderPrice





T = TypeVar("T", bound="SubmitBundleResponse202ResultOrdersItem")



@_attrs_define
class SubmitBundleResponse202ResultOrdersItem:
    """ 
        Attributes:
            id (str): The draft's id, as given. Example: PND000000000901.
            outcome (SubmitBundleResponse202ResultOrdersItemOutcome): `submitted`: checked out, and sent as the bundle's
                order allows. `scheduled`: checked out and held for `sendAt`. `placed`: with `sendAt`, an nbn draft a technician
                attends, placed now with its booked appointment rather than held. `refused`: not checked out, and still a draft
                in the bundle.
            reason (CheckoutBlockedReason | None): Why it was refused, or null.
            message (None | str): What to do about `reason`, in words for this draft.
            price (DraftOrderPrice | None): For `price_changed`, the price today to accept; else null. Null too for a key
                without `billing:read`.
     """

    id: str
    outcome: SubmitBundleResponse202ResultOrdersItemOutcome
    reason: CheckoutBlockedReason | None
    message: None | str
    price: DraftOrderPrice | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.draft_order_price import DraftOrderPrice # noqa: PLC0415
        id = self.id

        outcome: str = self.outcome

        reason: None | str
        if isinstance(self.reason, str):
            reason = self.reason
        else:
            reason = self.reason

        message: None | str
        message = self.message

        price: dict[str, Any] | None
        if isinstance(self.price, DraftOrderPrice):
            price = self.price.to_dict()
        else:
            price = self.price


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "outcome": outcome,
            "reason": reason,
            "message": message,
            "price": price,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.draft_order_price import DraftOrderPrice # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        outcome = check_submit_bundle_response_202_result_orders_item_outcome(d.pop("outcome"))




        def _parse_reason(data: object) -> CheckoutBlockedReason | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_0 = check_checkout_blocked_reason(data)



                return reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckoutBlockedReason | None, data)

        reason = _parse_reason(d.pop("reason"))


        def _parse_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message = _parse_message(d.pop("message"))


        def _parse_price(data: object) -> DraftOrderPrice | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                price_type_0 = DraftOrderPrice.from_dict(data)



                return price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DraftOrderPrice | None, data)

        price = _parse_price(d.pop("price"))


        submit_bundle_response_202_result_orders_item = cls(
            id=id,
            outcome=outcome,
            reason=reason,
            message=message,
            price=price,
        )


        submit_bundle_response_202_result_orders_item.additional_properties = d
        return submit_bundle_response_202_result_orders_item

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
