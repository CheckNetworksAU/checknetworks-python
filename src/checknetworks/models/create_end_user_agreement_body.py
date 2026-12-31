from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_agreement_body_method import check_create_end_user_agreement_body_method
from ..models.create_end_user_agreement_body_method import CreateEndUserAgreementBodyMethod
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CreateEndUserAgreementBody")



@_attrs_define
class CreateEndUserAgreementBody:
    """ 
        Attributes:
            assignment_id (UUID): The service, by its `assignmentId` from `GET /end-users/{endUser}/services`.
            agreed_on (datetime.date): The day they agreed, today or earlier. Example: 2026-08-31.
            method (CreateEndUserAgreementBodyMethod):
            told_text (str): What you told them about who you are, and who owns the network the service runs on.
            plan_name (None | str | Unset): The plan they agreed to. Leave it out for the plan the service is on.
     """

    assignment_id: UUID
    agreed_on: datetime.date
    method: CreateEndUserAgreementBodyMethod
    told_text: str
    plan_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        assignment_id = str(self.assignment_id)

        agreed_on = self.agreed_on.isoformat()

        method: str = self.method

        told_text = self.told_text

        plan_name: None | str | Unset
        if isinstance(self.plan_name, Unset):
            plan_name = UNSET
        else:
            plan_name = self.plan_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "assignmentId": assignment_id,
            "agreedOn": agreed_on,
            "method": method,
            "toldText": told_text,
        })
        if plan_name is not UNSET:
            field_dict["planName"] = plan_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        assignment_id = UUID(d.pop("assignmentId"))




        agreed_on = datetime.date.fromisoformat(d.pop("agreedOn"))




        method = check_create_end_user_agreement_body_method(d.pop("method"))




        told_text = d.pop("toldText")

        def _parse_plan_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan_name = _parse_plan_name(d.pop("planName", UNSET))


        create_end_user_agreement_body = cls(
            assignment_id=assignment_id,
            agreed_on=agreed_on,
            method=method,
            told_text=told_text,
            plan_name=plan_name,
        )


        create_end_user_agreement_body.additional_properties = d
        return create_end_user_agreement_body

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
