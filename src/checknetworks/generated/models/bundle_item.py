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
from typing import cast






T = TypeVar("T", bound="BundleItem")



@_attrs_define
class BundleItem:
    """ One item of a bundle: a data order, a number order or a voice trunk, in the bundle's order.

        Attributes:
            id (str): The item's own id: a data order's carrier order id once placed, else its `PND` reference; a number
                order's `id`; a trunk's id in the bundle, which `POST /numbers` takes as `trunk` to put numbers on it. Example:
                PND000000000901.
            kind (BundleItemKind):
            href (None | str): Where the item is read on its own: the data order once the carrier has it, the number order,
                or the trunk once it is set up. Null until then.
            label (str): What the portal calls the item. Example: Data order PND000000000901.
            position (int): Its place in the bundle; 1 is first.
            waits_for_previous (bool): Whether it starts only once every item above it has completed. Numbers on the
                bundle's own trunk always do.
            state (BundleItemState): `draft` until it is released, `inProgress` once it has been sent, then `completed`, or
                `failed` when it ended without completing.
            waiting_for (list[str]): The ids of the items above it it is still waiting on.
            outcome_reason (None | str): Why it ended without completing, or null.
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
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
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
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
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
