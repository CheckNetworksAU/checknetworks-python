from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.dfv_statement_live_type_0_approval_type_0 import DfvStatementLiveType0ApprovalType0
  from ..models.dfv_support_channel import DfvSupportChannel





T = TypeVar("T", bound="DfvStatementLiveType0")



@_attrs_define
class DfvStatementLiveType0:
    """ What your end users see now. Null while nothing is published.

        Attributes:
            safety_commitment (None | str):
            continuity_commitment (None | str):
            non_payment_commitment (None | str):
            contact_instructions (None | str):
            support_organisations (None | str):
            accessibility_note (None | str):
            channels (list[DfvSupportChannel]):
            approval (DfvStatementLiveType0ApprovalType0 | None):
     """

    safety_commitment: None | str
    continuity_commitment: None | str
    non_payment_commitment: None | str
    contact_instructions: None | str
    support_organisations: None | str
    accessibility_note: None | str
    channels: list[DfvSupportChannel]
    approval: DfvStatementLiveType0ApprovalType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.dfv_statement_live_type_0_approval_type_0 import DfvStatementLiveType0ApprovalType0 # noqa: PLC0415
        from ..models.dfv_support_channel import DfvSupportChannel # noqa: PLC0415
        safety_commitment: None | str
        safety_commitment = self.safety_commitment

        continuity_commitment: None | str
        continuity_commitment = self.continuity_commitment

        non_payment_commitment: None | str
        non_payment_commitment = self.non_payment_commitment

        contact_instructions: None | str
        contact_instructions = self.contact_instructions

        support_organisations: None | str
        support_organisations = self.support_organisations

        accessibility_note: None | str
        accessibility_note = self.accessibility_note

        channels = []
        for channels_item_data in self.channels:
            channels_item = channels_item_data.to_dict()
            channels.append(channels_item)



        approval: dict[str, Any] | None
        if isinstance(self.approval, DfvStatementLiveType0ApprovalType0):
            approval = self.approval.to_dict()
        else:
            approval = self.approval


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "safetyCommitment": safety_commitment,
            "continuityCommitment": continuity_commitment,
            "nonPaymentCommitment": non_payment_commitment,
            "contactInstructions": contact_instructions,
            "supportOrganisations": support_organisations,
            "accessibilityNote": accessibility_note,
            "channels": channels,
            "approval": approval,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dfv_statement_live_type_0_approval_type_0 import DfvStatementLiveType0ApprovalType0 # noqa: PLC0415
        from ..models.dfv_support_channel import DfvSupportChannel # noqa: PLC0415
        d = dict(src_dict)
        def _parse_safety_commitment(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        safety_commitment = _parse_safety_commitment(d.pop("safetyCommitment"))


        def _parse_continuity_commitment(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        continuity_commitment = _parse_continuity_commitment(d.pop("continuityCommitment"))


        def _parse_non_payment_commitment(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        non_payment_commitment = _parse_non_payment_commitment(d.pop("nonPaymentCommitment"))


        def _parse_contact_instructions(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contact_instructions = _parse_contact_instructions(d.pop("contactInstructions"))


        def _parse_support_organisations(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        support_organisations = _parse_support_organisations(d.pop("supportOrganisations"))


        def _parse_accessibility_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        accessibility_note = _parse_accessibility_note(d.pop("accessibilityNote"))


        channels = []
        _channels = d.pop("channels")
        for channels_item_data in (_channels):
            channels_item = DfvSupportChannel.from_dict(channels_item_data)



            channels.append(channels_item)


        def _parse_approval(data: object) -> DfvStatementLiveType0ApprovalType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                approval_type_0 = DfvStatementLiveType0ApprovalType0.from_dict(data)



                return approval_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DfvStatementLiveType0ApprovalType0 | None, data)

        approval = _parse_approval(d.pop("approval"))


        dfv_statement_live_type_0 = cls(
            safety_commitment=safety_commitment,
            continuity_commitment=continuity_commitment,
            non_payment_commitment=non_payment_commitment,
            contact_instructions=contact_instructions,
            support_organisations=support_organisations,
            accessibility_note=accessibility_note,
            channels=channels,
            approval=approval,
        )


        dfv_statement_live_type_0.additional_properties = d
        return dfv_statement_live_type_0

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
