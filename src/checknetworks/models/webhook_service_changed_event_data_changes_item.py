from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_service_changed_event_data_changes_item_field import check_webhook_service_changed_event_data_changes_item_field
from ..models.webhook_service_changed_event_data_changes_item_field import WebhookServiceChangedEventDataChangesItemField
from typing import cast






T = TypeVar("T", bound="WebhookServiceChangedEventDataChangesItem")



@_attrs_define
class WebhookServiceChangedEventDataChangesItem:
    """ 
        Attributes:
            field (WebhookServiceChangedEventDataChangesItemField): The service's field, as `GET
                /transit/services/{serviceNumber}` names it.
            from_ (int | None | str): Its value before: Mbps for `commitMbps`, `burstLimitMbps` and `portSpeedMbps`, and
                `none` or `burst_95th` for `burstPolicy`. Null for a burst limit on a service that did not burst. Example: 500.
            to (int | None | str): Its value after, in the same terms. Example: 1000.
     """

    field: WebhookServiceChangedEventDataChangesItemField
    from_: int | None | str
    to: int | None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        field: str = self.field

        from_: int | None | str
        from_ = self.from_

        to: int | None | str
        to = self.to


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "field": field,
            "from": from_,
            "to": to,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = check_webhook_service_changed_event_data_changes_item_field(d.pop("field"))




        def _parse_from_(data: object) -> int | None | str:
            if data is None:
                return data
            return cast(int | None | str, data)

        from_ = _parse_from_(d.pop("from"))


        def _parse_to(data: object) -> int | None | str:
            if data is None:
                return data
            return cast(int | None | str, data)

        to = _parse_to(d.pop("to"))


        webhook_service_changed_event_data_changes_item = cls(
            field=field,
            from_=from_,
            to=to,
        )


        webhook_service_changed_event_data_changes_item.additional_properties = d
        return webhook_service_changed_event_data_changes_item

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
