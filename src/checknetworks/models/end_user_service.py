from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_service_kind import check_end_user_service_kind
from ..models.end_user_service_kind import EndUserServiceKind
from ..models.suspension_takes_effect_type_1 import check_suspension_takes_effect_type_1
from ..models.suspension_takes_effect_type_1 import SuspensionTakesEffectType1
from ..models.suspension_takes_effect_type_2_type_1 import check_suspension_takes_effect_type_2_type_1
from ..models.suspension_takes_effect_type_2_type_1 import SuspensionTakesEffectType2Type1
from ..models.suspension_takes_effect_type_3_type_1 import check_suspension_takes_effect_type_3_type_1
from ..models.suspension_takes_effect_type_3_type_1 import SuspensionTakesEffectType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserService")



@_attrs_define
class EndUserService:
    """ A service an end user owns, or a number they hold.

        Attributes:
            kind (EndUserServiceKind): What the service is. A Residential Line is `residentialLine`, read at `/residential-
                lines/{username}`. A Teams Direct Routing service is `teamsDirectRouting`, read at `/teams-direct-
                routing/{label}`. A Voice API application is `voiceApplication`, read at `/voice/applications/{applicationId}`.
                `trunk` is a SIP trunk, read at `/trunks/{username}`.
            reference (str): The reference the service's own calls take. For a data service it is
                the service reference. For a trunk or a Residential Line it is the SIP
                username. For a Teams Direct Routing service it is its label. For a
                number it is the number. For an IP transit service it
                is the service number.
                For a Voice API application, a fax plan or a hosted PBX it is the id. A closed hosted PBX is not
                listed.
                 Example: AVC000123456789.
            label (None | str | Unset): A name that helps tell it apart, such as a data service's username or a number's
                label.
            status (None | str | Unset): The service's own status, as its own calls show it.
            suspension_takes_effect (None | SuspensionTakesEffectType1 | SuspensionTakesEffectType2Type1 |
                SuspensionTakesEffectType3Type1 | Unset): On a suspended data service, how soon the suspension takes effect. It
                is `within 15 minutes` for a service we cut, which includes a service handed to you at layer 2 on your
                interconnect. It is `within 1 business day` for an Opticomm L3 service, which the carrier suspends for us. Null
                while the service is not suspended. Example: within 15 minutes.
            assignment_id (None | Unset | UUID): The billed assignment the service carries, when it has one. End it with
                `DELETE /end-users/{endUser}/services/{assignmentId}`. Always null for a
                number.
            product (None | str | Unset): The product the assignment bills.
            starts_on (datetime.date | None | Unset):
            ends_on (datetime.date | None | Unset): The last day the assignment is billed, once it has been ended.
     """

    kind: EndUserServiceKind
    reference: str
    label: None | str | Unset = UNSET
    status: None | str | Unset = UNSET
    suspension_takes_effect: None | SuspensionTakesEffectType1 | SuspensionTakesEffectType2Type1 | SuspensionTakesEffectType3Type1 | Unset = UNSET
    assignment_id: None | Unset | UUID = UNSET
    product: None | str | Unset = UNSET
    starts_on: datetime.date | None | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        reference = self.reference

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        suspension_takes_effect: None | str | Unset
        if isinstance(self.suspension_takes_effect, Unset):
            suspension_takes_effect = UNSET
        elif isinstance(self.suspension_takes_effect, str):
            suspension_takes_effect = self.suspension_takes_effect
        elif isinstance(self.suspension_takes_effect, str):
            suspension_takes_effect = self.suspension_takes_effect
        elif isinstance(self.suspension_takes_effect, str):
            suspension_takes_effect = self.suspension_takes_effect
        else:
            suspension_takes_effect = self.suspension_takes_effect

        assignment_id: None | str | Unset
        if isinstance(self.assignment_id, Unset):
            assignment_id = UNSET
        elif isinstance(self.assignment_id, UUID):
            assignment_id = str(self.assignment_id)
        else:
            assignment_id = self.assignment_id

        product: None | str | Unset
        if isinstance(self.product, Unset):
            product = UNSET
        else:
            product = self.product

        starts_on: None | str | Unset
        if isinstance(self.starts_on, Unset):
            starts_on = UNSET
        elif isinstance(self.starts_on, datetime.date):
            starts_on = self.starts_on.isoformat()
        else:
            starts_on = self.starts_on

        ends_on: None | str | Unset
        if isinstance(self.ends_on, Unset):
            ends_on = UNSET
        elif isinstance(self.ends_on, datetime.date):
            ends_on = self.ends_on.isoformat()
        else:
            ends_on = self.ends_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "reference": reference,
        })
        if label is not UNSET:
            field_dict["label"] = label
        if status is not UNSET:
            field_dict["status"] = status
        if suspension_takes_effect is not UNSET:
            field_dict["suspensionTakesEffect"] = suspension_takes_effect
        if assignment_id is not UNSET:
            field_dict["assignmentId"] = assignment_id
        if product is not UNSET:
            field_dict["product"] = product
        if starts_on is not UNSET:
            field_dict["startsOn"] = starts_on
        if ends_on is not UNSET:
            field_dict["endsOn"] = ends_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_end_user_service_kind(d.pop("kind"))




        reference = d.pop("reference")

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_suspension_takes_effect(data: object) -> None | SuspensionTakesEffectType1 | SuspensionTakesEffectType2Type1 | SuspensionTakesEffectType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_suspension_takes_effect_type_1 = check_suspension_takes_effect_type_1(data)



                return componentsschemas_suspension_takes_effect_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_suspension_takes_effect_type_2_type_1 = check_suspension_takes_effect_type_2_type_1(data)



                return componentsschemas_suspension_takes_effect_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_suspension_takes_effect_type_3_type_1 = check_suspension_takes_effect_type_3_type_1(data)



                return componentsschemas_suspension_takes_effect_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SuspensionTakesEffectType1 | SuspensionTakesEffectType2Type1 | SuspensionTakesEffectType3Type1 | Unset, data)

        suspension_takes_effect = _parse_suspension_takes_effect(d.pop("suspensionTakesEffect", UNSET))


        def _parse_assignment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignment_id_type_0 = UUID(data)



                return assignment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assignment_id = _parse_assignment_id(d.pop("assignmentId", UNSET))


        def _parse_product(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product = _parse_product(d.pop("product", UNSET))


        def _parse_starts_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                starts_on_type_0 = datetime.date.fromisoformat(data)



                return starts_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        starts_on = _parse_starts_on(d.pop("startsOn", UNSET))


        def _parse_ends_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_on_type_0 = datetime.date.fromisoformat(data)



                return ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        ends_on = _parse_ends_on(d.pop("endsOn", UNSET))


        end_user_service = cls(
            kind=kind,
            reference=reference,
            label=label,
            status=status,
            suspension_takes_effect=suspension_takes_effect,
            assignment_id=assignment_id,
            product=product,
            starts_on=starts_on,
            ends_on=ends_on,
        )


        end_user_service.additional_properties = d
        return end_user_service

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
