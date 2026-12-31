from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_credit_assessment import EndUserCreditAssessment
  from ..models.end_user_deposit import EndUserDeposit
  from ..models.end_user_guarantor import EndUserGuarantor
  from ..models.end_user_withdrawn_record import EndUserWithdrawnRecord





T = TypeVar("T", bound="GetEndUserCreditRecordsResponse200Result")



@_attrs_define
class GetEndUserCreditRecordsResponse200Result:
    """ 
        Attributes:
            assessments (list[EndUserCreditAssessment]):
            guarantors (list[EndUserGuarantor]):
            deposits (list[EndUserDeposit]):
            services_needing_assessment (list[str]): A residential customer's services on a contract of more than a month,
                while no assessment is on record.
            withdrawn (list[EndUserWithdrawnRecord]): Credit records you withdrew because they were saved in error, newest
                first.
     """

    assessments: list[EndUserCreditAssessment]
    guarantors: list[EndUserGuarantor]
    deposits: list[EndUserDeposit]
    services_needing_assessment: list[str]
    withdrawn: list[EndUserWithdrawnRecord]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_credit_assessment import EndUserCreditAssessment # noqa: PLC0415
        from ..models.end_user_deposit import EndUserDeposit # noqa: PLC0415
        from ..models.end_user_guarantor import EndUserGuarantor # noqa: PLC0415
        from ..models.end_user_withdrawn_record import EndUserWithdrawnRecord # noqa: PLC0415
        assessments = []
        for assessments_item_data in self.assessments:
            assessments_item = assessments_item_data.to_dict()
            assessments.append(assessments_item)



        guarantors = []
        for guarantors_item_data in self.guarantors:
            guarantors_item = guarantors_item_data.to_dict()
            guarantors.append(guarantors_item)



        deposits = []
        for deposits_item_data in self.deposits:
            deposits_item = deposits_item_data.to_dict()
            deposits.append(deposits_item)



        services_needing_assessment = self.services_needing_assessment



        withdrawn = []
        for withdrawn_item_data in self.withdrawn:
            withdrawn_item = withdrawn_item_data.to_dict()
            withdrawn.append(withdrawn_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "assessments": assessments,
            "guarantors": guarantors,
            "deposits": deposits,
            "servicesNeedingAssessment": services_needing_assessment,
            "withdrawn": withdrawn,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_credit_assessment import EndUserCreditAssessment # noqa: PLC0415
        from ..models.end_user_deposit import EndUserDeposit # noqa: PLC0415
        from ..models.end_user_guarantor import EndUserGuarantor # noqa: PLC0415
        from ..models.end_user_withdrawn_record import EndUserWithdrawnRecord # noqa: PLC0415
        d = dict(src_dict)
        assessments = []
        _assessments = d.pop("assessments")
        for assessments_item_data in (_assessments):
            assessments_item = EndUserCreditAssessment.from_dict(assessments_item_data)



            assessments.append(assessments_item)


        guarantors = []
        _guarantors = d.pop("guarantors")
        for guarantors_item_data in (_guarantors):
            guarantors_item = EndUserGuarantor.from_dict(guarantors_item_data)



            guarantors.append(guarantors_item)


        deposits = []
        _deposits = d.pop("deposits")
        for deposits_item_data in (_deposits):
            deposits_item = EndUserDeposit.from_dict(deposits_item_data)



            deposits.append(deposits_item)


        services_needing_assessment = cast(list[str], d.pop("servicesNeedingAssessment"))


        withdrawn = []
        _withdrawn = d.pop("withdrawn")
        for withdrawn_item_data in (_withdrawn):
            withdrawn_item = EndUserWithdrawnRecord.from_dict(withdrawn_item_data)



            withdrawn.append(withdrawn_item)


        get_end_user_credit_records_response_200_result = cls(
            assessments=assessments,
            guarantors=guarantors,
            deposits=deposits,
            services_needing_assessment=services_needing_assessment,
            withdrawn=withdrawn,
        )


        get_end_user_credit_records_response_200_result.additional_properties = d
        return get_end_user_credit_records_response_200_result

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
