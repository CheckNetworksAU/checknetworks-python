from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.otp_outcome_status import check_otp_outcome_status
from ..models.otp_outcome_status import OtpOutcomeStatus
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="OtpOutcome")



@_attrs_define
class OtpOutcome:
    """ An Entra MFA code we accepted and are sending.

        Attributes:
            status (OtpOutcomeStatus): Always `accepted`. Every other outcome is an error.
            id (None | UUID): Our ID for the request. A repeat of a `nonce` answers with the first request's ID. Example:
                a7e3c9d1-2b4f-4c8e-9d6a-5f1e0b3c7a29.
     """

    status: OtpOutcomeStatus
    id: None | UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        id: None | str
        if isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "id": id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_otp_outcome_status(d.pop("status"))




        def _parse_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)



                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        id = _parse_id(d.pop("id"))


        otp_outcome = cls(
            status=status,
            id=id,
        )


        otp_outcome.additional_properties = d
        return otp_outcome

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
