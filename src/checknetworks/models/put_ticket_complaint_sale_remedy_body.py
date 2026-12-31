from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.put_ticket_complaint_sale_remedy_body_remedy import check_put_ticket_complaint_sale_remedy_body_remedy
from ..models.put_ticket_complaint_sale_remedy_body_remedy import PutTicketComplaintSaleRemedyBodyRemedy
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PutTicketComplaintSaleRemedyBody")



@_attrs_define
class PutTicketComplaintSaleRemedyBody:
    """ 
        Attributes:
            said (str): What they were told. Example: The plan has unlimited calls to mobiles..
            correct_information (str): The correct information you gave them. Example: Calls to mobiles are charged per
                minute on this plan..
            corrected_on (datetime.date): The day you gave them the correct information, today or earlier. Example:
                2026-08-31.
            remedy (PutTicketComplaintSaleRemedyBodyRemedy): What you did, or agreed to do, for them. Example: termination.
            published_corrected (bool): Whether the information you publish is now right. Example: True.
            service (None | Unset | UUID): The service it was about: its `assignmentId`, from
                `GET /end-users/{endUser}/services`. Required when `remedy` is
                `termination`.
                 Example: 4b8e2d17-6c3f-4a90-9d5e-1f7a3c6b2e08.
            remedied_on (datetime.date | None | Unset): The day the remedy was done, today or earlier. Leave it out until it
                is. Example: 2026-09-02.
     """

    said: str
    correct_information: str
    corrected_on: datetime.date
    remedy: PutTicketComplaintSaleRemedyBodyRemedy
    published_corrected: bool
    service: None | Unset | UUID = UNSET
    remedied_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        said = self.said

        correct_information = self.correct_information

        corrected_on = self.corrected_on.isoformat()

        remedy: str = self.remedy

        published_corrected = self.published_corrected

        service: None | str | Unset
        if isinstance(self.service, Unset):
            service = UNSET
        elif isinstance(self.service, UUID):
            service = str(self.service)
        else:
            service = self.service

        remedied_on: None | str | Unset
        if isinstance(self.remedied_on, Unset):
            remedied_on = UNSET
        elif isinstance(self.remedied_on, datetime.date):
            remedied_on = self.remedied_on.isoformat()
        else:
            remedied_on = self.remedied_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "said": said,
            "correctInformation": correct_information,
            "correctedOn": corrected_on,
            "remedy": remedy,
            "publishedCorrected": published_corrected,
        })
        if service is not UNSET:
            field_dict["service"] = service
        if remedied_on is not UNSET:
            field_dict["remediedOn"] = remedied_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        said = d.pop("said")

        correct_information = d.pop("correctInformation")

        corrected_on = datetime.date.fromisoformat(d.pop("correctedOn"))




        remedy = check_put_ticket_complaint_sale_remedy_body_remedy(d.pop("remedy"))




        published_corrected = d.pop("publishedCorrected")

        def _parse_service(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_0 = UUID(data)



                return service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        service = _parse_service(d.pop("service", UNSET))


        def _parse_remedied_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                remedied_on_type_0 = datetime.date.fromisoformat(data)



                return remedied_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        remedied_on = _parse_remedied_on(d.pop("remediedOn", UNSET))


        put_ticket_complaint_sale_remedy_body = cls(
            said=said,
            correct_information=correct_information,
            corrected_on=corrected_on,
            remedy=remedy,
            published_corrected=published_corrected,
            service=service,
            remedied_on=remedied_on,
        )


        put_ticket_complaint_sale_remedy_body.additional_properties = d
        return put_ticket_complaint_sale_remedy_body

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
