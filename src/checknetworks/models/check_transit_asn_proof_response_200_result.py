from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.check_transit_asn_proof_response_200_result_outcome import check_check_transit_asn_proof_response_200_result_outcome
from ..models.check_transit_asn_proof_response_200_result_outcome import CheckTransitAsnProofResponse200ResultOutcome
from typing import cast






T = TypeVar("T", bound="CheckTransitAsnProofResponse200Result")



@_attrs_define
class CheckTransitAsnProofResponse200Result:
    """ 
        Attributes:
            id (int):  Example: 812.
            verified (bool): True when the code was right. Give the `id` as `asnProofId` on `POST /transit/orders`.
            outcome (CheckTransitAsnProofResponse200ResultOutcome):
     """

    id: int
    verified: bool
    outcome: CheckTransitAsnProofResponse200ResultOutcome
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        verified = self.verified

        outcome: str = self.outcome


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "verified": verified,
            "outcome": outcome,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        verified = d.pop("verified")

        outcome = check_check_transit_asn_proof_response_200_result_outcome(d.pop("outcome"))




        check_transit_asn_proof_response_200_result = cls(
            id=id,
            verified=verified,
            outcome=outcome,
        )


        check_transit_asn_proof_response_200_result.additional_properties = d
        return check_transit_asn_proof_response_200_result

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
