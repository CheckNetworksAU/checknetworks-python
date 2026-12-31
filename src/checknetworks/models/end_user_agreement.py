from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_agreement_method import check_end_user_agreement_method
from ..models.end_user_agreement_method import EndUserAgreementMethod
from ..models.end_user_agreement_recorded_via import check_end_user_agreement_recorded_via
from ..models.end_user_agreement_recorded_via import EndUserAgreementRecordedVia
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.end_user_agreement_comparison_type_0 import EndUserAgreementComparisonType0
  from ..models.end_user_agreement_files_item import EndUserAgreementFilesItem





T = TypeVar("T", bound="EndUserAgreement")



@_attrs_define
class EndUserAgreement:
    """ The record that an end user agreed to a contract with you.

        Attributes:
            id (UUID):  Example: 6d2f9b14-8a37-4c51-b0e9-3f7c1a5d8e42.
            assignment_id (None | UUID): The `assignmentId` the service had when it was recorded. Null once that assignment
                is removed. Example: 4b8e2d17-6c3f-4a90-9d5e-1f7a3c6b2e08.
            service (str): The service's name when it was recorded.
            plan_name (str):  Example: Home 1000.
            agreed_on (datetime.date):  Example: 2026-08-31.
            method (EndUserAgreementMethod):
            told_text (str): What the end user was told about you and whoever supplies the service.
            recorded_via (EndUserAgreementRecordedVia): Where it was recorded. `end_user` is their own plan change, placed
                at once.
            comparison (EndUserAgreementComparisonType0 | None): What a plan change showed them before they sent it. Null
                for any other agreement.
            files (list[EndUserAgreementFilesItem]):
            created_at (datetime.datetime | None):
     """

    id: UUID
    assignment_id: None | UUID
    service: str
    plan_name: str
    agreed_on: datetime.date
    method: EndUserAgreementMethod
    told_text: str
    recorded_via: EndUserAgreementRecordedVia
    comparison: EndUserAgreementComparisonType0 | None
    files: list[EndUserAgreementFilesItem]
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_agreement_comparison_type_0 import EndUserAgreementComparisonType0 # noqa: PLC0415
        from ..models.end_user_agreement_files_item import EndUserAgreementFilesItem # noqa: PLC0415
        id = str(self.id)

        assignment_id: None | str
        if isinstance(self.assignment_id, UUID):
            assignment_id = str(self.assignment_id)
        else:
            assignment_id = self.assignment_id

        service = self.service

        plan_name = self.plan_name

        agreed_on = self.agreed_on.isoformat()

        method: str = self.method

        told_text = self.told_text

        recorded_via: str = self.recorded_via

        comparison: dict[str, Any] | None
        if isinstance(self.comparison, EndUserAgreementComparisonType0):
            comparison = self.comparison.to_dict()
        else:
            comparison = self.comparison

        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)



        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "assignmentId": assignment_id,
            "service": service,
            "planName": plan_name,
            "agreedOn": agreed_on,
            "method": method,
            "toldText": told_text,
            "recordedVia": recorded_via,
            "comparison": comparison,
            "files": files,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_agreement_comparison_type_0 import EndUserAgreementComparisonType0 # noqa: PLC0415
        from ..models.end_user_agreement_files_item import EndUserAgreementFilesItem # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_assignment_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignment_id_type_0 = UUID(data)



                return assignment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        assignment_id = _parse_assignment_id(d.pop("assignmentId"))


        service = d.pop("service")

        plan_name = d.pop("planName")

        agreed_on = datetime.date.fromisoformat(d.pop("agreedOn"))




        method = check_end_user_agreement_method(d.pop("method"))




        told_text = d.pop("toldText")

        recorded_via = check_end_user_agreement_recorded_via(d.pop("recordedVia"))




        def _parse_comparison(data: object) -> EndUserAgreementComparisonType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                comparison_type_0 = EndUserAgreementComparisonType0.from_dict(data)



                return comparison_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserAgreementComparisonType0 | None, data)

        comparison = _parse_comparison(d.pop("comparison"))


        files = []
        _files = d.pop("files")
        for files_item_data in (_files):
            files_item = EndUserAgreementFilesItem.from_dict(files_item_data)



            files.append(files_item)


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        end_user_agreement = cls(
            id=id,
            assignment_id=assignment_id,
            service=service,
            plan_name=plan_name,
            agreed_on=agreed_on,
            method=method,
            told_text=told_text,
            recorded_via=recorded_via,
            comparison=comparison,
            files=files,
            created_at=created_at,
        )


        end_user_agreement.additional_properties = d
        return end_user_agreement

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
