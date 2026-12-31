from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_safety_record_representatives_item_authorities_item import check_end_user_safety_record_representatives_item_authorities_item
from ..models.end_user_safety_record_representatives_item_authorities_item import EndUserSafetyRecordRepresentativesItemAuthoritiesItem
from ..models.end_user_safety_record_representatives_item_decision_type_1 import check_end_user_safety_record_representatives_item_decision_type_1
from ..models.end_user_safety_record_representatives_item_decision_type_1 import EndUserSafetyRecordRepresentativesItemDecisionType1
from ..models.end_user_safety_record_representatives_item_decision_type_2_type_1 import check_end_user_safety_record_representatives_item_decision_type_2_type_1
from ..models.end_user_safety_record_representatives_item_decision_type_2_type_1 import EndUserSafetyRecordRepresentativesItemDecisionType2Type1
from ..models.end_user_safety_record_representatives_item_decision_type_3_type_1 import check_end_user_safety_record_representatives_item_decision_type_3_type_1
from ..models.end_user_safety_record_representatives_item_decision_type_3_type_1 import EndUserSafetyRecordRepresentativesItemDecisionType3Type1
from ..models.end_user_safety_record_representatives_item_status import check_end_user_safety_record_representatives_item_status
from ..models.end_user_safety_record_representatives_item_status import EndUserSafetyRecordRepresentativesItemStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserSafetyRecordRepresentativesItem")



@_attrs_define
class EndUserSafetyRecordRepresentativesItem:
    """ 
        Attributes:
            id (UUID): The representative's `id`.
            name (str):
            authorities (list[EndUserSafetyRecordRepresentativesItemAuthoritiesItem]): The areas they may act on. `full`
                covers every area.
            status (EndUserSafetyRecordRepresentativesItemStatus):
            has_portal_login (bool): Whether they can sign in to the end-user portal for this end user.
            decision (EndUserSafetyRecordRepresentativesItemDecisionType1 |
                EndUserSafetyRecordRepresentativesItemDecisionType2Type1 |
                EndUserSafetyRecordRepresentativesItemDecisionType3Type1 | None | Unset): Null until it is reviewed.
            decided_on (datetime.date | None | Unset):
     """

    id: UUID
    name: str
    authorities: list[EndUserSafetyRecordRepresentativesItemAuthoritiesItem]
    status: EndUserSafetyRecordRepresentativesItemStatus
    has_portal_login: bool
    decision: EndUserSafetyRecordRepresentativesItemDecisionType1 | EndUserSafetyRecordRepresentativesItemDecisionType2Type1 | EndUserSafetyRecordRepresentativesItemDecisionType3Type1 | None | Unset = UNSET
    decided_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        authorities = []
        for authorities_item_data in self.authorities:
            authorities_item: str = authorities_item_data
            authorities.append(authorities_item)



        status: str = self.status

        has_portal_login = self.has_portal_login

        decision: None | str | Unset
        if isinstance(self.decision, Unset):
            decision = UNSET
        elif isinstance(self.decision, str):
            decision = self.decision
        elif isinstance(self.decision, str):
            decision = self.decision
        elif isinstance(self.decision, str):
            decision = self.decision
        else:
            decision = self.decision

        decided_on: None | str | Unset
        if isinstance(self.decided_on, Unset):
            decided_on = UNSET
        elif isinstance(self.decided_on, datetime.date):
            decided_on = self.decided_on.isoformat()
        else:
            decided_on = self.decided_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "authorities": authorities,
            "status": status,
            "hasPortalLogin": has_portal_login,
        })
        if decision is not UNSET:
            field_dict["decision"] = decision
        if decided_on is not UNSET:
            field_dict["decidedOn"] = decided_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        authorities = []
        _authorities = d.pop("authorities")
        for authorities_item_data in (_authorities):
            authorities_item = check_end_user_safety_record_representatives_item_authorities_item(authorities_item_data)



            authorities.append(authorities_item)


        status = check_end_user_safety_record_representatives_item_status(d.pop("status"))




        has_portal_login = d.pop("hasPortalLogin")

        def _parse_decision(data: object) -> EndUserSafetyRecordRepresentativesItemDecisionType1 | EndUserSafetyRecordRepresentativesItemDecisionType2Type1 | EndUserSafetyRecordRepresentativesItemDecisionType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_1 = check_end_user_safety_record_representatives_item_decision_type_1(data)



                return decision_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_2_type_1 = check_end_user_safety_record_representatives_item_decision_type_2_type_1(data)



                return decision_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decision_type_3_type_1 = check_end_user_safety_record_representatives_item_decision_type_3_type_1(data)



                return decision_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserSafetyRecordRepresentativesItemDecisionType1 | EndUserSafetyRecordRepresentativesItemDecisionType2Type1 | EndUserSafetyRecordRepresentativesItemDecisionType3Type1 | None | Unset, data)

        decision = _parse_decision(d.pop("decision", UNSET))


        def _parse_decided_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_on_type_0 = datetime.date.fromisoformat(data)



                return decided_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        decided_on = _parse_decided_on(d.pop("decidedOn", UNSET))


        end_user_safety_record_representatives_item = cls(
            id=id,
            name=name,
            authorities=authorities,
            status=status,
            has_portal_login=has_portal_login,
            decision=decision,
            decided_on=decided_on,
        )


        end_user_safety_record_representatives_item.additional_properties = d
        return end_user_safety_record_representatives_item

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
