from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.event_type_item_reference_type_type_1 import check_event_type_item_reference_type_type_1
from ..models.event_type_item_reference_type_type_1 import EventTypeItemReferenceTypeType1
from ..models.event_type_item_reference_type_type_2_type_1 import check_event_type_item_reference_type_type_2_type_1
from ..models.event_type_item_reference_type_type_2_type_1 import EventTypeItemReferenceTypeType2Type1
from ..models.event_type_item_reference_type_type_3_type_1 import check_event_type_item_reference_type_type_3_type_1
from ..models.event_type_item_reference_type_type_3_type_1 import EventTypeItemReferenceTypeType3Type1
from typing import cast






T = TypeVar("T", bound="EventTypeItem")



@_attrs_define
class EventTypeItem:
    """ One event you can subscribe to. `GET /webhooks/event-types` and `GET /watch/event-types` both list items of this
    shape.

        Attributes:
            value (str): The value to send in a webhook's `events` or a watch's `eventTypes`. Example: outage.closed.
            label (str): How this event is described to a reader, as the notification emails name it. Example: Outage
                Resolved.
            reference_type (EventTypeItemReferenceTypeType1 | EventTypeItemReferenceTypeType2Type1 |
                EventTypeItemReferenceTypeType3Type1 | None): The kind of watched thing this event applies to. It matches a
                watch's own `referenceType`. Null on the webhook list, because a webhook is not about one kind of reference.
                Example: outage.
     """

    value: str
    label: str
    reference_type: EventTypeItemReferenceTypeType1 | EventTypeItemReferenceTypeType2Type1 | EventTypeItemReferenceTypeType3Type1 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        value = self.value

        label = self.label

        reference_type: None | str
        if isinstance(self.reference_type, str):
            reference_type = self.reference_type
        elif isinstance(self.reference_type, str):
            reference_type = self.reference_type
        elif isinstance(self.reference_type, str):
            reference_type = self.reference_type
        else:
            reference_type = self.reference_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "value": value,
            "label": label,
            "referenceType": reference_type,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        label = d.pop("label")

        def _parse_reference_type(data: object) -> EventTypeItemReferenceTypeType1 | EventTypeItemReferenceTypeType2Type1 | EventTypeItemReferenceTypeType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reference_type_type_1 = check_event_type_item_reference_type_type_1(data)



                return reference_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reference_type_type_2_type_1 = check_event_type_item_reference_type_type_2_type_1(data)



                return reference_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reference_type_type_3_type_1 = check_event_type_item_reference_type_type_3_type_1(data)



                return reference_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EventTypeItemReferenceTypeType1 | EventTypeItemReferenceTypeType2Type1 | EventTypeItemReferenceTypeType3Type1 | None, data)

        reference_type = _parse_reference_type(d.pop("referenceType"))


        event_type_item = cls(
            value=value,
            label=label,
            reference_type=reference_type,
        )


        event_type_item.additional_properties = d
        return event_type_item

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
