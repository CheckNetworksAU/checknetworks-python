from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.bundle_item_kind import BundleItemKind
from ..models.bundle_item_kind import check_bundle_item_kind
from ..models.bundle_item_state import BundleItemState
from ..models.bundle_item_state import check_bundle_item_state
from ..models.checkout_blocked_reason import check_checkout_blocked_reason
from ..models.checkout_blocked_reason import CheckoutBlockedReason
from typing import cast

if TYPE_CHECKING:
  from ..models.bundle_item_draft_removal_type_0 import BundleItemDraftRemovalType0
  from ..models.draft_order_price import DraftOrderPrice





T = TypeVar("T", bound="BundleItem")



@_attrs_define
class BundleItem:
    """ One item of a bundle, in the bundle's order. It is a data order, a number order or a voice trunk.

        Attributes:
            id (str): The item's own id. For a data order it is the carrier order id once placed, and its `PND` reference
                before then. For a number order it is the order's `id`. For a trunk it is the trunk's id in the bundle. Send
                that id as `trunk` to `POST /numbers` to put numbers on the trunk. Example: PND000000000901.
            kind (BundleItemKind):
            href (None | str): Where you read the item on its own. That is the data order once the carrier has it, the
                number order, or the trunk once it is set up. Null until then.
            label (str): What the portal calls the item. Example: Data order PND000000000901.
            position (int): Its place in the bundle. 1 is first.
            waits_for_previous (bool): Whether it starts only once every item above it has completed. Numbers on the
                bundle's own trunk always do.
            state (BundleItemState): `draft` until it is released. `inProgress` once it has been sent, and also while we
                resend an order the carrier asked us to try again. Then `completed`, or `failed` when it ended without
                completing.
            waiting_for (list[str]): The ids of the items above it it is still waiting on.
            outcome_reason (None | str): Why it ended without completing, or null.
            price (DraftOrderPrice | None): A draft data order's price today. When `checkoutBlockedReason` is
                `price_changed`, this is the new price to accept. Null for any other item, for a draft with no plan or one your
                prices do not cover, and for a key without `billing:read`.
            can_checkout (bool | None): Whether this draft data order can be checked out now. Null for any item that is not
                a draft data order still to be sent.
            checkout_blocked_reason (CheckoutBlockedReason | None): Why it cannot be checked out now. A submit that names
                the item refuses it with this reason. Null when it can be, and for any item that is not a draft data order still
                to be sent.
            checkout_blocked_message (None | str): What to do about `checkoutBlockedReason`, in words for this draft.
                Example: The price has gone up since this draft was added. Accept the new price to check it out..
            draft_removal (BundleItemDraftRemovalType0 | None): When this draft is removed if you do not check it out. Null
                for anything we never remove. That is a delayed order, an order the carrier already has, a draft that has been
                checked out, a number order or a trunk.
     """

    id: str
    kind: BundleItemKind
    href: None | str
    label: str
    position: int
    waits_for_previous: bool
    state: BundleItemState
    waiting_for: list[str]
    outcome_reason: None | str
    price: DraftOrderPrice | None
    can_checkout: bool | None
    checkout_blocked_reason: CheckoutBlockedReason | None
    checkout_blocked_message: None | str
    draft_removal: BundleItemDraftRemovalType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.bundle_item_draft_removal_type_0 import BundleItemDraftRemovalType0 # noqa: PLC0415
        from ..models.draft_order_price import DraftOrderPrice # noqa: PLC0415
        id = self.id

        kind: str = self.kind

        href: None | str
        href = self.href

        label = self.label

        position = self.position

        waits_for_previous = self.waits_for_previous

        state: str = self.state

        waiting_for = self.waiting_for



        outcome_reason: None | str
        outcome_reason = self.outcome_reason

        price: dict[str, Any] | None
        if isinstance(self.price, DraftOrderPrice):
            price = self.price.to_dict()
        else:
            price = self.price

        can_checkout: bool | None
        can_checkout = self.can_checkout

        checkout_blocked_reason: None | str
        if isinstance(self.checkout_blocked_reason, str):
            checkout_blocked_reason = self.checkout_blocked_reason
        else:
            checkout_blocked_reason = self.checkout_blocked_reason

        checkout_blocked_message: None | str
        checkout_blocked_message = self.checkout_blocked_message

        draft_removal: dict[str, Any] | None
        if isinstance(self.draft_removal, BundleItemDraftRemovalType0):
            draft_removal = self.draft_removal.to_dict()
        else:
            draft_removal = self.draft_removal


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "href": href,
            "label": label,
            "position": position,
            "waitsForPrevious": waits_for_previous,
            "state": state,
            "waitingFor": waiting_for,
            "outcomeReason": outcome_reason,
            "price": price,
            "canCheckout": can_checkout,
            "checkoutBlockedReason": checkout_blocked_reason,
            "checkoutBlockedMessage": checkout_blocked_message,
            "draftRemoval": draft_removal,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bundle_item_draft_removal_type_0 import BundleItemDraftRemovalType0 # noqa: PLC0415
        from ..models.draft_order_price import DraftOrderPrice # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        kind = check_bundle_item_kind(d.pop("kind"))




        def _parse_href(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        href = _parse_href(d.pop("href"))


        label = d.pop("label")

        position = d.pop("position")

        waits_for_previous = d.pop("waitsForPrevious")

        state = check_bundle_item_state(d.pop("state"))




        waiting_for = cast(list[str], d.pop("waitingFor"))


        def _parse_outcome_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outcome_reason = _parse_outcome_reason(d.pop("outcomeReason"))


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


        def _parse_can_checkout(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        can_checkout = _parse_can_checkout(d.pop("canCheckout"))


        def _parse_checkout_blocked_reason(data: object) -> CheckoutBlockedReason | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checkout_blocked_reason_type_0 = check_checkout_blocked_reason(data)



                return checkout_blocked_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckoutBlockedReason | None, data)

        checkout_blocked_reason = _parse_checkout_blocked_reason(d.pop("checkoutBlockedReason"))


        def _parse_checkout_blocked_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        checkout_blocked_message = _parse_checkout_blocked_message(d.pop("checkoutBlockedMessage"))


        def _parse_draft_removal(data: object) -> BundleItemDraftRemovalType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                draft_removal_type_0 = BundleItemDraftRemovalType0.from_dict(data)



                return draft_removal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BundleItemDraftRemovalType0 | None, data)

        draft_removal = _parse_draft_removal(d.pop("draftRemoval"))


        bundle_item = cls(
            id=id,
            kind=kind,
            href=href,
            label=label,
            position=position,
            waits_for_previous=waits_for_previous,
            state=state,
            waiting_for=waiting_for,
            outcome_reason=outcome_reason,
            price=price,
            can_checkout=can_checkout,
            checkout_blocked_reason=checkout_blocked_reason,
            checkout_blocked_message=checkout_blocked_message,
            draft_removal=draft_removal,
        )


        bundle_item.additional_properties = d
        return bundle_item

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
