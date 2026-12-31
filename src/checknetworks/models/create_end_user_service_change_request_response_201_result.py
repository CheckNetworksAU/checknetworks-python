from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_service_change_request_response_201_result_action import check_create_end_user_service_change_request_response_201_result_action
from ..models.create_end_user_service_change_request_response_201_result_action import CreateEndUserServiceChangeRequestResponse201ResultAction
from ..models.create_end_user_service_change_request_response_201_result_outcome import check_create_end_user_service_change_request_response_201_result_outcome
from ..models.create_end_user_service_change_request_response_201_result_outcome import CreateEndUserServiceChangeRequestResponse201ResultOutcome
from typing import cast






T = TypeVar("T", bound="CreateEndUserServiceChangeRequestResponse201Result")



@_attrs_define
class CreateEndUserServiceChangeRequestResponse201Result:
    """ 
        Attributes:
            action (CreateEndUserServiceChangeRequestResponse201ResultAction):
            outcome (CreateEndUserServiceChangeRequestResponse201ResultOutcome):
            ticket_ref (None | str): The ticket the change is on, as `GET /tickets/{ticketRef}` takes it. Null when
                `ordered`.
     """

    action: CreateEndUserServiceChangeRequestResponse201ResultAction
    outcome: CreateEndUserServiceChangeRequestResponse201ResultOutcome
    ticket_ref: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        action: str = self.action

        outcome: str = self.outcome

        ticket_ref: None | str
        ticket_ref = self.ticket_ref


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "action": action,
            "outcome": outcome,
            "ticketRef": ticket_ref,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = check_create_end_user_service_change_request_response_201_result_action(d.pop("action"))




        outcome = check_create_end_user_service_change_request_response_201_result_outcome(d.pop("outcome"))




        def _parse_ticket_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ticket_ref = _parse_ticket_ref(d.pop("ticketRef"))


        create_end_user_service_change_request_response_201_result = cls(
            action=action,
            outcome=outcome,
            ticket_ref=ticket_ref,
        )


        create_end_user_service_change_request_response_201_result.additional_properties = d
        return create_end_user_service_change_request_response_201_result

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
