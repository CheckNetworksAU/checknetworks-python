from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.res_line_resolution_action import check_res_line_resolution_action
from ..models.res_line_resolution_action import ResLineResolutionAction
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ResLineResolution")



@_attrs_define
class ResLineResolution:
    """ What happens to a Res Line that a change would leave with no number. A request refused with `409`
    `res_line_needs_number` names each line in `error.resLines`. Send the request again with one of these for each line.
    The change and the choice are then made together.

        Attributes:
            residential_line (str): The line's SIP username, as `/residential-lines/{username}` names it. Example: res-4821.
            action (ResLineResolutionAction): `allocate_number` orders a new number like the one leaving. It uses the same
                emergency address unless `emergencyAddressId` names another. We bill it like any number. `move_number` puts
                `number`, another of your active numbers, on the line and routes it there. `suspend` stops the line making and
                taking calls until you resume it. It keeps billing. `cancel` cancels the line for good. A line in contract has
                an early termination charge. You see and accept it on the line's page in the portal, so `cancel` answers `422`
                for that line. Choose another resolution here.
            number (str | Unset): For `move_number`, the number to move to the line, E.164 digits. Example: 61755512346.
            emergency_address_id (UUID | Unset): For `allocate_number`, the new number's emergency address. Defaults to the
                leaving number's.
     """

    residential_line: str
    action: ResLineResolutionAction
    number: str | Unset = UNSET
    emergency_address_id: UUID | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        residential_line = self.residential_line

        action: str = self.action

        number = self.number

        emergency_address_id: str | Unset = UNSET
        if not isinstance(self.emergency_address_id, Unset):
            emergency_address_id = str(self.emergency_address_id)


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "residentialLine": residential_line,
            "action": action,
        })
        if number is not UNSET:
            field_dict["number"] = number
        if emergency_address_id is not UNSET:
            field_dict["emergencyAddressId"] = emergency_address_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        residential_line = d.pop("residentialLine")

        action = check_res_line_resolution_action(d.pop("action"))




        number = d.pop("number", UNSET)

        _emergency_address_id = d.pop("emergencyAddressId", UNSET)
        emergency_address_id: UUID | Unset
        if isinstance(_emergency_address_id,  Unset):
            emergency_address_id = UNSET
        else:
            emergency_address_id = UUID(_emergency_address_id)




        res_line_resolution = cls(
            residential_line=residential_line,
            action=action,
            number=number,
            emergency_address_id=emergency_address_id,
        )

        return res_line_resolution

