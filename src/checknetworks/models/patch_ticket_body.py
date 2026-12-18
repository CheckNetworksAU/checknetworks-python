from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.patch_ticket_body_complaint_outcome import check_patch_ticket_body_complaint_outcome
from ..models.patch_ticket_body_complaint_outcome import PatchTicketBodyComplaintOutcome
from ..models.patch_ticket_body_status import check_patch_ticket_body_status
from ..models.patch_ticket_body_status import PatchTicketBodyStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="PatchTicketBody")



@_attrs_define
class PatchTicketBody:
    """ `status`, or `externalRef` and `metadata` alone to change only your own reference on the ticket.

        Attributes:
            status (PatchTicketBodyStatus | Unset): Required unless the request sends `externalRef` or `metadata`.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines and Teams Direct Routing services count as one kind, so a trunk
                and a line cannot share one either. A port in takes one too, kept for the port. The list's `externalRef` filter
                matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an SMS sender request
                when you ask for the sender. Send null to clear it. Null when none is set. Example: CUST-1042.
            metadata (Metadata | None | Unset): Your own key-value pairs, as `Metadata` describes them. The map you send
                replaces the one we hold. `{}` or null clears it.
            complaint_outcome (PatchTicketBodyComplaintOutcome | Unset): The outcome recorded when resolving a complaint.
                The default is `resolved`. It is ignored for other tickets.
            comment (str | Unset): A public reply posted with the status change.
     """

    status: PatchTicketBodyStatus | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    complaint_outcome: PatchTicketBodyComplaintOutcome | Unset = UNSET
    comment: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, Metadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        complaint_outcome: str | Unset = UNSET
        if not isinstance(self.complaint_outcome, Unset):
            complaint_outcome = self.complaint_outcome


        comment = self.comment


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if complaint_outcome is not UNSET:
            field_dict["complaintOutcome"] = complaint_outcome
        if comment is not UNSET:
            field_dict["comment"] = comment

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: PatchTicketBodyStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_patch_ticket_body_status(_status)




        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        def _parse_metadata(data: object) -> Metadata | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_metadata_input_type_0 = Metadata.from_dict(data)



                return componentsschemas_metadata_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Metadata | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))


        _complaint_outcome = d.pop("complaintOutcome", UNSET)
        complaint_outcome: PatchTicketBodyComplaintOutcome | Unset
        if isinstance(_complaint_outcome,  Unset):
            complaint_outcome = UNSET
        else:
            complaint_outcome = check_patch_ticket_body_complaint_outcome(_complaint_outcome)




        comment = d.pop("comment", UNSET)

        patch_ticket_body = cls(
            status=status,
            external_ref=external_ref,
            metadata=metadata,
            complaint_outcome=complaint_outcome,
            comment=comment,
        )


        patch_ticket_body.additional_properties = d
        return patch_ticket_body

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
