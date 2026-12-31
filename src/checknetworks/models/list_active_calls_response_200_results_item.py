from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.list_active_calls_response_200_results_item_direction_type_1 import check_list_active_calls_response_200_results_item_direction_type_1
from ..models.list_active_calls_response_200_results_item_direction_type_1 import ListActiveCallsResponse200ResultsItemDirectionType1
from ..models.list_active_calls_response_200_results_item_direction_type_2_type_1 import check_list_active_calls_response_200_results_item_direction_type_2_type_1
from ..models.list_active_calls_response_200_results_item_direction_type_2_type_1 import ListActiveCallsResponse200ResultsItemDirectionType2Type1
from ..models.list_active_calls_response_200_results_item_direction_type_3_type_1 import check_list_active_calls_response_200_results_item_direction_type_3_type_1
from ..models.list_active_calls_response_200_results_item_direction_type_3_type_1 import ListActiveCallsResponse200ResultsItemDirectionType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ListActiveCallsResponse200ResultsItem")



@_attrs_define
class ListActiveCallsResponse200ResultsItem:
    """ 
        Attributes:
            call_id (str | Unset): The call's id; hang it up with `POST /voice/calls/{callId}/hangup`.
            trunk (None | str | Unset): The sipUsername of the trunk the call is on, a Teams Direct Routing service's
                `label` or a Voice API application's `id`.
            direction (ListActiveCallsResponse200ResultsItemDirectionType1 |
                ListActiveCallsResponse200ResultsItemDirectionType2Type1 |
                ListActiveCallsResponse200ResultsItemDirectionType3Type1 | None | Unset):
            from_ (None | str | Unset): The calling number, digits only. Example: 61755500001.
            to (str | Unset): The called number, digits only. Example: 61712345678.
            started_at (datetime.datetime | Unset):
            answered_at (datetime.datetime | None | Unset): Null while the call is ringing.
            emergency (bool | Unset): True for a call to 000, 112 or 106, which is never hung up.
     """

    call_id: str | Unset = UNSET
    trunk: None | str | Unset = UNSET
    direction: ListActiveCallsResponse200ResultsItemDirectionType1 | ListActiveCallsResponse200ResultsItemDirectionType2Type1 | ListActiveCallsResponse200ResultsItemDirectionType3Type1 | None | Unset = UNSET
    from_: None | str | Unset = UNSET
    to: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    answered_at: datetime.datetime | None | Unset = UNSET
    emergency: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        call_id = self.call_id

        trunk: None | str | Unset
        if isinstance(self.trunk, Unset):
            trunk = UNSET
        else:
            trunk = self.trunk

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        elif isinstance(self.direction, str):
            direction = self.direction
        elif isinstance(self.direction, str):
            direction = self.direction
        elif isinstance(self.direction, str):
            direction = self.direction
        else:
            direction = self.direction

        from_: None | str | Unset
        if isinstance(self.from_, Unset):
            from_ = UNSET
        else:
            from_ = self.from_

        to = self.to

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        answered_at: None | str | Unset
        if isinstance(self.answered_at, Unset):
            answered_at = UNSET
        elif isinstance(self.answered_at, datetime.datetime):
            answered_at = self.answered_at.isoformat()
        else:
            answered_at = self.answered_at

        emergency = self.emergency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if call_id is not UNSET:
            field_dict["callId"] = call_id
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if direction is not UNSET:
            field_dict["direction"] = direction
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if answered_at is not UNSET:
            field_dict["answeredAt"] = answered_at
        if emergency is not UNSET:
            field_dict["emergency"] = emergency

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        call_id = d.pop("callId", UNSET)

        def _parse_trunk(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trunk = _parse_trunk(d.pop("trunk", UNSET))


        def _parse_direction(data: object) -> ListActiveCallsResponse200ResultsItemDirectionType1 | ListActiveCallsResponse200ResultsItemDirectionType2Type1 | ListActiveCallsResponse200ResultsItemDirectionType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_1 = check_list_active_calls_response_200_results_item_direction_type_1(data)



                return direction_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_2_type_1 = check_list_active_calls_response_200_results_item_direction_type_2_type_1(data)



                return direction_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_3_type_1 = check_list_active_calls_response_200_results_item_direction_type_3_type_1(data)



                return direction_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListActiveCallsResponse200ResultsItemDirectionType1 | ListActiveCallsResponse200ResultsItemDirectionType2Type1 | ListActiveCallsResponse200ResultsItemDirectionType3Type1 | None | Unset, data)

        direction = _parse_direction(d.pop("direction", UNSET))


        def _parse_from_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_ = _parse_from_(d.pop("from", UNSET))


        to = d.pop("to", UNSET)

        _started_at = d.pop("startedAt", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at,  Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)




        def _parse_answered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                answered_at_type_0 = datetime.datetime.fromisoformat(data)



                return answered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        answered_at = _parse_answered_at(d.pop("answeredAt", UNSET))


        emergency = d.pop("emergency", UNSET)

        list_active_calls_response_200_results_item = cls(
            call_id=call_id,
            trunk=trunk,
            direction=direction,
            from_=from_,
            to=to,
            started_at=started_at,
            answered_at=answered_at,
            emergency=emergency,
        )


        list_active_calls_response_200_results_item.additional_properties = d
        return list_active_calls_response_200_results_item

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
