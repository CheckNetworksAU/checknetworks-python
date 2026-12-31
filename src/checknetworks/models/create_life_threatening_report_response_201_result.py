from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID






T = TypeVar("T", bound="CreateLifeThreateningReportResponse201Result")



@_attrs_define
class CreateLifeThreateningReportResponse201Result:
    """ 
        Attributes:
            ticket (str): The ticket's `reference`. Example: INC-7F3K2Q.
            unwelcome_case (UUID): The case, for `GET /unwelcome-cases/{caseId}`, which needs the `safety:read` scope.
            support_phone (str): Our phone number, answered at any hour. Example: 1800 718 449.
     """

    ticket: str
    unwelcome_case: UUID
    support_phone: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        ticket = self.ticket

        unwelcome_case = str(self.unwelcome_case)

        support_phone = self.support_phone


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ticket": ticket,
            "unwelcomeCase": unwelcome_case,
            "supportPhone": support_phone,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ticket = d.pop("ticket")

        unwelcome_case = UUID(d.pop("unwelcomeCase"))




        support_phone = d.pop("supportPhone")

        create_life_threatening_report_response_201_result = cls(
            ticket=ticket,
            unwelcome_case=unwelcome_case,
            support_phone=support_phone,
        )


        create_life_threatening_report_response_201_result.additional_properties = d
        return create_life_threatening_report_response_201_result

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
