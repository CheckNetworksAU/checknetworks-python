from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_sale_remedy_remedy import check_ticket_sale_remedy_remedy
from ..models.ticket_sale_remedy_remedy import TicketSaleRemedyRemedy
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="TicketSaleRemedy")



@_attrs_define
class TicketSaleRemedy:
    """ The inaccurate information an end user was given at the sale, and how you put it right.

        Attributes:
            said (str): What they were told. Example: The plan has unlimited calls to mobiles..
            correct_information (str): The correct information you gave them. Example: Calls to mobiles are charged per
                minute on this plan..
            corrected_on (datetime.date): The day you gave them the correct information. Example: 2026-08-31.
            remedy (TicketSaleRemedyRemedy): `correction` is the correct information only, `termination` is ending
                the service with no fee, `refund` is a refund or credit, and
                `equivalent_service` is another service in its place.
                 Example: termination.
            service (None | UUID): The `assignmentId` of the service it was about. Null when none is recorded. Example:
                4b8e2d17-6c3f-4a90-9d5e-1f7a3c6b2e08.
            remedied_on (datetime.date | None): The day the remedy was done. Null until it is.
            published_corrected (bool): Whether the information you publish is now right. Example: True.
     """

    said: str
    correct_information: str
    corrected_on: datetime.date
    remedy: TicketSaleRemedyRemedy
    service: None | UUID
    remedied_on: datetime.date | None
    published_corrected: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        said = self.said

        correct_information = self.correct_information

        corrected_on = self.corrected_on.isoformat()

        remedy: str = self.remedy

        service: None | str
        if isinstance(self.service, UUID):
            service = str(self.service)
        else:
            service = self.service

        remedied_on: None | str
        if isinstance(self.remedied_on, datetime.date):
            remedied_on = self.remedied_on.isoformat()
        else:
            remedied_on = self.remedied_on

        published_corrected = self.published_corrected


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "said": said,
            "correctInformation": correct_information,
            "correctedOn": corrected_on,
            "remedy": remedy,
            "service": service,
            "remediedOn": remedied_on,
            "publishedCorrected": published_corrected,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        said = d.pop("said")

        correct_information = d.pop("correctInformation")

        corrected_on = datetime.date.fromisoformat(d.pop("correctedOn"))




        remedy = check_ticket_sale_remedy_remedy(d.pop("remedy"))




        def _parse_service(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_type_0 = UUID(data)



                return service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        service = _parse_service(d.pop("service"))


        def _parse_remedied_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                remedied_on_type_0 = datetime.date.fromisoformat(data)



                return remedied_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        remedied_on = _parse_remedied_on(d.pop("remediedOn"))


        published_corrected = d.pop("publishedCorrected")

        ticket_sale_remedy = cls(
            said=said,
            correct_information=correct_information,
            corrected_on=corrected_on,
            remedy=remedy,
            service=service,
            remedied_on=remedied_on,
            published_corrected=published_corrected,
        )


        ticket_sale_remedy.additional_properties = d
        return ticket_sale_remedy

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
