from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sales_lead_type import check_sales_lead_type
from ..models.sales_lead_type import SalesLeadType
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.related_place import RelatedPlace
  from ..models.sales_lead_intent_score import SalesLeadIntentScore





T = TypeVar("T", bound="SalesLead")



@_attrs_define
class SalesLead:
    """ 
        Attributes:
            id (str | Unset): NBN unique identifier for this Sales Lead record Example: SLE000000000000.
            creation_date (datetime.datetime | Unset): Date and time when the Sales Lead was first created. Sales Lead
                creationDate can be before or after IntentScore refreshDate.
            type_ (SalesLeadType | Unset): Intent Score Sales Lead Type Example: CustomerIntentScore.
            related_place (RelatedPlace | Unset):
            intent (SalesLeadIntentScore | Unset):
     """

    id: str | Unset = UNSET
    creation_date: datetime.datetime | Unset = UNSET
    type_: SalesLeadType | Unset = UNSET
    related_place: RelatedPlace | Unset = UNSET
    intent: SalesLeadIntentScore | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.related_place import RelatedPlace # noqa: PLC0415
        from ..models.sales_lead_intent_score import SalesLeadIntentScore # noqa: PLC0415
        id = self.id

        creation_date: str | Unset = UNSET
        if not isinstance(self.creation_date, Unset):
            creation_date = self.creation_date.isoformat()

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        related_place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.related_place, Unset):
            related_place = self.related_place.to_dict()

        intent: dict[str, Any] | Unset = UNSET
        if not isinstance(self.intent, Unset):
            intent = self.intent.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if creation_date is not UNSET:
            field_dict["creationDate"] = creation_date
        if type_ is not UNSET:
            field_dict["type"] = type_
        if related_place is not UNSET:
            field_dict["relatedPlace"] = related_place
        if intent is not UNSET:
            field_dict["intent"] = intent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.related_place import RelatedPlace # noqa: PLC0415
        from ..models.sales_lead_intent_score import SalesLeadIntentScore # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _creation_date = d.pop("creationDate", UNSET)
        creation_date: datetime.datetime | Unset
        if isinstance(_creation_date,  Unset):
            creation_date = UNSET
        else:
            creation_date = datetime.datetime.fromisoformat(_creation_date)




        _type_ = d.pop("type", UNSET)
        type_: SalesLeadType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_sales_lead_type(_type_)




        _related_place = d.pop("relatedPlace", UNSET)
        related_place: RelatedPlace | Unset
        if isinstance(_related_place,  Unset):
            related_place = UNSET
        else:
            related_place = RelatedPlace.from_dict(_related_place)




        _intent = d.pop("intent", UNSET)
        intent: SalesLeadIntentScore | Unset
        if isinstance(_intent,  Unset):
            intent = UNSET
        else:
            intent = SalesLeadIntentScore.from_dict(_intent)




        sales_lead = cls(
            id=id,
            creation_date=creation_date,
            type_=type_,
            related_place=related_place,
            intent=intent,
        )


        sales_lead.additional_properties = d
        return sales_lead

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
