from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.webhook_price_rise_event_data_changes_item import WebhookPriceRiseEventDataChangesItem





T = TypeVar("T", bound="WebhookPriceRiseEventData")



@_attrs_define
class WebhookPriceRiseEventData:
    """ 
        Attributes:
            currency (str):  Example: AUD.
            changes (list[WebhookPriceRiseEventDataChangesItem]):
     """

    currency: str
    changes: list[WebhookPriceRiseEventDataChangesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.webhook_price_rise_event_data_changes_item import WebhookPriceRiseEventDataChangesItem # noqa: PLC0415
        currency = self.currency

        changes = []
        for changes_item_data in self.changes:
            changes_item = changes_item_data.to_dict()
            changes.append(changes_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "currency": currency,
            "changes": changes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_price_rise_event_data_changes_item import WebhookPriceRiseEventDataChangesItem # noqa: PLC0415
        d = dict(src_dict)
        currency = d.pop("currency")

        changes = []
        _changes = d.pop("changes")
        for changes_item_data in (_changes):
            changes_item = WebhookPriceRiseEventDataChangesItem.from_dict(changes_item_data)



            changes.append(changes_item)


        webhook_price_rise_event_data = cls(
            currency=currency,
            changes=changes,
        )


        webhook_price_rise_event_data.additional_properties = d
        return webhook_price_rise_event_data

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
