from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PutComplianceComplaintsProcessBody")



@_attrs_define
class PutComplianceComplaintsProcessBody:
    """ 
        Attributes:
            process_summary (None | str | Unset):
            outage_process_summary (None | str | Unset):
            contact_phone (None | str | Unset):
            contact_email (None | str | Unset):
            contact_url (None | str | Unset):
            contact_postal_address (None | str | Unset):
            hours (None | str | Unset):
            outage_procedures_url (None | str | Unset):
            outage_updates (None | str | Unset):
            outage_information (None | str | Unset):
            outage_remedies (None | str | Unset):
            outage_bulk_offer (None | str | Unset):
     """

    process_summary: None | str | Unset = UNSET
    outage_process_summary: None | str | Unset = UNSET
    contact_phone: None | str | Unset = UNSET
    contact_email: None | str | Unset = UNSET
    contact_url: None | str | Unset = UNSET
    contact_postal_address: None | str | Unset = UNSET
    hours: None | str | Unset = UNSET
    outage_procedures_url: None | str | Unset = UNSET
    outage_updates: None | str | Unset = UNSET
    outage_information: None | str | Unset = UNSET
    outage_remedies: None | str | Unset = UNSET
    outage_bulk_offer: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        process_summary: None | str | Unset
        if isinstance(self.process_summary, Unset):
            process_summary = UNSET
        else:
            process_summary = self.process_summary

        outage_process_summary: None | str | Unset
        if isinstance(self.outage_process_summary, Unset):
            outage_process_summary = UNSET
        else:
            outage_process_summary = self.outage_process_summary

        contact_phone: None | str | Unset
        if isinstance(self.contact_phone, Unset):
            contact_phone = UNSET
        else:
            contact_phone = self.contact_phone

        contact_email: None | str | Unset
        if isinstance(self.contact_email, Unset):
            contact_email = UNSET
        else:
            contact_email = self.contact_email

        contact_url: None | str | Unset
        if isinstance(self.contact_url, Unset):
            contact_url = UNSET
        else:
            contact_url = self.contact_url

        contact_postal_address: None | str | Unset
        if isinstance(self.contact_postal_address, Unset):
            contact_postal_address = UNSET
        else:
            contact_postal_address = self.contact_postal_address

        hours: None | str | Unset
        if isinstance(self.hours, Unset):
            hours = UNSET
        else:
            hours = self.hours

        outage_procedures_url: None | str | Unset
        if isinstance(self.outage_procedures_url, Unset):
            outage_procedures_url = UNSET
        else:
            outage_procedures_url = self.outage_procedures_url

        outage_updates: None | str | Unset
        if isinstance(self.outage_updates, Unset):
            outage_updates = UNSET
        else:
            outage_updates = self.outage_updates

        outage_information: None | str | Unset
        if isinstance(self.outage_information, Unset):
            outage_information = UNSET
        else:
            outage_information = self.outage_information

        outage_remedies: None | str | Unset
        if isinstance(self.outage_remedies, Unset):
            outage_remedies = UNSET
        else:
            outage_remedies = self.outage_remedies

        outage_bulk_offer: None | str | Unset
        if isinstance(self.outage_bulk_offer, Unset):
            outage_bulk_offer = UNSET
        else:
            outage_bulk_offer = self.outage_bulk_offer


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if process_summary is not UNSET:
            field_dict["processSummary"] = process_summary
        if outage_process_summary is not UNSET:
            field_dict["outageProcessSummary"] = outage_process_summary
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if contact_email is not UNSET:
            field_dict["contactEmail"] = contact_email
        if contact_url is not UNSET:
            field_dict["contactUrl"] = contact_url
        if contact_postal_address is not UNSET:
            field_dict["contactPostalAddress"] = contact_postal_address
        if hours is not UNSET:
            field_dict["hours"] = hours
        if outage_procedures_url is not UNSET:
            field_dict["outageProceduresUrl"] = outage_procedures_url
        if outage_updates is not UNSET:
            field_dict["outageUpdates"] = outage_updates
        if outage_information is not UNSET:
            field_dict["outageInformation"] = outage_information
        if outage_remedies is not UNSET:
            field_dict["outageRemedies"] = outage_remedies
        if outage_bulk_offer is not UNSET:
            field_dict["outageBulkOffer"] = outage_bulk_offer

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_process_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        process_summary = _parse_process_summary(d.pop("processSummary", UNSET))


        def _parse_outage_process_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outage_process_summary = _parse_outage_process_summary(d.pop("outageProcessSummary", UNSET))


        def _parse_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_phone = _parse_contact_phone(d.pop("contactPhone", UNSET))


        def _parse_contact_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_email = _parse_contact_email(d.pop("contactEmail", UNSET))


        def _parse_contact_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_url = _parse_contact_url(d.pop("contactUrl", UNSET))


        def _parse_contact_postal_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_postal_address = _parse_contact_postal_address(d.pop("contactPostalAddress", UNSET))


        def _parse_hours(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hours = _parse_hours(d.pop("hours", UNSET))


        def _parse_outage_procedures_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outage_procedures_url = _parse_outage_procedures_url(d.pop("outageProceduresUrl", UNSET))


        def _parse_outage_updates(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outage_updates = _parse_outage_updates(d.pop("outageUpdates", UNSET))


        def _parse_outage_information(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outage_information = _parse_outage_information(d.pop("outageInformation", UNSET))


        def _parse_outage_remedies(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outage_remedies = _parse_outage_remedies(d.pop("outageRemedies", UNSET))


        def _parse_outage_bulk_offer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outage_bulk_offer = _parse_outage_bulk_offer(d.pop("outageBulkOffer", UNSET))


        put_compliance_complaints_process_body = cls(
            process_summary=process_summary,
            outage_process_summary=outage_process_summary,
            contact_phone=contact_phone,
            contact_email=contact_email,
            contact_url=contact_url,
            contact_postal_address=contact_postal_address,
            hours=hours,
            outage_procedures_url=outage_procedures_url,
            outage_updates=outage_updates,
            outage_information=outage_information,
            outage_remedies=outage_remedies,
            outage_bulk_offer=outage_bulk_offer,
        )


        put_compliance_complaints_process_body.additional_properties = d
        return put_compliance_complaints_process_body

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
