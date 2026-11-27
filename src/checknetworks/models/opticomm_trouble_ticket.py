from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OpticommTroubleTicket")



@_attrs_define
class OpticommTroubleTicket:
    """ An unplanned outage. It is the carrier's own npis-networkoutage `TroubleTicket` document, verbatim. With
    `?extended=true` you get the fuller record, as upstream answers it. That adds the condition, reason, estimated
    restoration and comments. `oacIds` names only your own affected services. Comment authors are left out.

        Attributes:
            id (str | Unset):  Example: OTT000000005678.
            change_category (str | Unset):
            outage_priority (str | Unset):
            outage_condition (str | Unset): Extended only.
            outage_reason (str | Unset): Extended only.
            impacted_location (list[str] | Unset): Impacted community names.
            outage_status (str | Unset):
            outage_raised (str | Unset):
            estimated_restoration_date (str | Unset): Extended only.
            outage_resolved (bool | Unset):
            comments (list[Any] | Unset): As upstream sends them. They are strings on the extended record and objects
                (dateCreated, text) otherwise. Authors are left out either way.
            oac_ids (list[str] | Unset): Your affected services (OAC ids). Only yours are listed.
     """

    id: str | Unset = UNSET
    change_category: str | Unset = UNSET
    outage_priority: str | Unset = UNSET
    outage_condition: str | Unset = UNSET
    outage_reason: str | Unset = UNSET
    impacted_location: list[str] | Unset = UNSET
    outage_status: str | Unset = UNSET
    outage_raised: str | Unset = UNSET
    estimated_restoration_date: str | Unset = UNSET
    outage_resolved: bool | Unset = UNSET
    comments: list[Any] | Unset = UNSET
    oac_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        change_category = self.change_category

        outage_priority = self.outage_priority

        outage_condition = self.outage_condition

        outage_reason = self.outage_reason

        impacted_location: list[str] | Unset = UNSET
        if not isinstance(self.impacted_location, Unset):
            impacted_location = self.impacted_location



        outage_status = self.outage_status

        outage_raised = self.outage_raised

        estimated_restoration_date = self.estimated_restoration_date

        outage_resolved = self.outage_resolved

        comments: list[Any] | Unset = UNSET
        if not isinstance(self.comments, Unset):
            comments = self.comments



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
        if outage_priority is not UNSET:
            field_dict["outagePriority"] = outage_priority
        if outage_condition is not UNSET:
            field_dict["outageCondition"] = outage_condition
        if outage_reason is not UNSET:
            field_dict["outageReason"] = outage_reason
        if impacted_location is not UNSET:
            field_dict["impactedLocation"] = impacted_location
        if outage_status is not UNSET:
            field_dict["outageStatus"] = outage_status
        if outage_raised is not UNSET:
            field_dict["outageRaised"] = outage_raised
        if estimated_restoration_date is not UNSET:
            field_dict["estimatedRestorationDate"] = estimated_restoration_date
        if outage_resolved is not UNSET:
            field_dict["outageResolved"] = outage_resolved
        if comments is not UNSET:
            field_dict["comments"] = comments
        if oac_ids is not UNSET:
            field_dict["oacIds"] = oac_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        change_category = d.pop("changeCategory", UNSET)

        outage_priority = d.pop("outagePriority", UNSET)

        outage_condition = d.pop("outageCondition", UNSET)

        outage_reason = d.pop("outageReason", UNSET)

        impacted_location = cast(list[str], d.pop("impactedLocation", UNSET))


        outage_status = d.pop("outageStatus", UNSET)

        outage_raised = d.pop("outageRaised", UNSET)

        estimated_restoration_date = d.pop("estimatedRestorationDate", UNSET)

        outage_resolved = d.pop("outageResolved", UNSET)

        comments = cast(list[Any], d.pop("comments", UNSET))


        oac_ids = cast(list[str], d.pop("oacIds", UNSET))


        opticomm_trouble_ticket = cls(
            id=id,
            change_category=change_category,
            outage_priority=outage_priority,
            outage_condition=outage_condition,
            outage_reason=outage_reason,
            impacted_location=impacted_location,
            outage_status=outage_status,
            outage_raised=outage_raised,
            estimated_restoration_date=estimated_restoration_date,
            outage_resolved=outage_resolved,
            comments=comments,
            oac_ids=oac_ids,
        )


        opticomm_trouble_ticket.additional_properties = d
        return opticomm_trouble_ticket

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
