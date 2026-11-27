from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OpticommChangeRequest")



@_attrs_define
class OpticommChangeRequest:
    """ A planned outage (change work). It is the carrier's own npis-networkoutage `ChangeRequest` document, verbatim.
    `oacIds` names only your own affected services.

        Attributes:
            id (str | Unset):  Example: OCR000000001234.
            change_category (str | Unset):
            date_created (str | Unset):
            change_type (str | Unset):
            change_status (str | Unset):
            change_description (str | Unset):
            impacted_location (list[str] | Unset): Impacted community names.
            outage_start (str | Unset):
            outage_end (str | Unset):
            outage_duration (str | Unset):
            interruption1 (str | Unset):
            interruption2 (str | Unset):
            interruption3 (str | Unset):
            interruption4 (str | Unset):
            interruption5 (str | Unset):
            oac_ids (list[str] | Unset): Your affected services (OAC ids). Only yours are listed.
     """

    id: str | Unset = UNSET
    change_category: str | Unset = UNSET
    date_created: str | Unset = UNSET
    change_type: str | Unset = UNSET
    change_status: str | Unset = UNSET
    change_description: str | Unset = UNSET
    impacted_location: list[str] | Unset = UNSET
    outage_start: str | Unset = UNSET
    outage_end: str | Unset = UNSET
    outage_duration: str | Unset = UNSET
    interruption1: str | Unset = UNSET
    interruption2: str | Unset = UNSET
    interruption3: str | Unset = UNSET
    interruption4: str | Unset = UNSET
    interruption5: str | Unset = UNSET
    oac_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        change_category = self.change_category

        date_created = self.date_created

        change_type = self.change_type

        change_status = self.change_status

        change_description = self.change_description

        impacted_location: list[str] | Unset = UNSET
        if not isinstance(self.impacted_location, Unset):
            impacted_location = self.impacted_location



        outage_start = self.outage_start

        outage_end = self.outage_end

        outage_duration = self.outage_duration

        interruption1 = self.interruption1

        interruption2 = self.interruption2

        interruption3 = self.interruption3

        interruption4 = self.interruption4

        interruption5 = self.interruption5

        oac_ids: list[str] | Unset = UNSET
        if not isinstance(self.oac_ids, Unset):
            oac_ids = self.oac_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if change_category is not UNSET:
            field_dict["changeCategory"] = change_category
        if date_created is not UNSET:
            field_dict["dateCreated"] = date_created
        if change_type is not UNSET:
            field_dict["changeType"] = change_type
        if change_status is not UNSET:
            field_dict["changeStatus"] = change_status
        if change_description is not UNSET:
            field_dict["changeDescription"] = change_description
        if impacted_location is not UNSET:
            field_dict["impactedLocation"] = impacted_location
        if outage_start is not UNSET:
            field_dict["outageStart"] = outage_start
        if outage_end is not UNSET:
            field_dict["outageEnd"] = outage_end
        if outage_duration is not UNSET:
            field_dict["outageDuration"] = outage_duration
        if interruption1 is not UNSET:
            field_dict["interruption1"] = interruption1
        if interruption2 is not UNSET:
            field_dict["interruption2"] = interruption2
        if interruption3 is not UNSET:
            field_dict["interruption3"] = interruption3
        if interruption4 is not UNSET:
            field_dict["interruption4"] = interruption4
        if interruption5 is not UNSET:
            field_dict["interruption5"] = interruption5
        if oac_ids is not UNSET:
            field_dict["oacIds"] = oac_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        change_category = d.pop("changeCategory", UNSET)

        date_created = d.pop("dateCreated", UNSET)

        change_type = d.pop("changeType", UNSET)

        change_status = d.pop("changeStatus", UNSET)

        change_description = d.pop("changeDescription", UNSET)

        impacted_location = cast(list[str], d.pop("impactedLocation", UNSET))


        outage_start = d.pop("outageStart", UNSET)

        outage_end = d.pop("outageEnd", UNSET)

        outage_duration = d.pop("outageDuration", UNSET)

        interruption1 = d.pop("interruption1", UNSET)

        interruption2 = d.pop("interruption2", UNSET)

        interruption3 = d.pop("interruption3", UNSET)

        interruption4 = d.pop("interruption4", UNSET)

        interruption5 = d.pop("interruption5", UNSET)

        oac_ids = cast(list[str], d.pop("oacIds", UNSET))


        opticomm_change_request = cls(
            id=id,
            change_category=change_category,
            date_created=date_created,
            change_type=change_type,
            change_status=change_status,
            change_description=change_description,
            impacted_location=impacted_location,
            outage_start=outage_start,
            outage_end=outage_end,
            outage_duration=outage_duration,
            interruption1=interruption1,
            interruption2=interruption2,
            interruption3=interruption3,
            interruption4=interruption4,
            interruption5=interruption5,
            oac_ids=oac_ids,
        )


        opticomm_change_request.additional_properties = d
        return opticomm_change_request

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
