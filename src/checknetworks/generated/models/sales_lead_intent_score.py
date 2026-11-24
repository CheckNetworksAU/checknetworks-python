from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sales_lead_intent_score_score import check_sales_lead_intent_score_score
from ..models.sales_lead_intent_score_score import SalesLeadIntentScoreScore
from ..models.sales_lead_intent_score_type import check_sales_lead_intent_score_type
from ..models.sales_lead_intent_score_type import SalesLeadIntentScoreType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="SalesLeadIntentScore")



@_attrs_define
class SalesLeadIntentScore:
    """ 
        Attributes:
            type_ (SalesLeadIntentScoreType | Unset): nbn Sales Lead Intent Type Example: CustomerIntentScore.
            content_category (str | Unset): nbn Sales Lead, Intent score content category
            score (SalesLeadIntentScoreScore | Unset): nbn Sales Lead Intent Score - Intent at a premises (LOC ID) is scored
                based on recency, frequency, and engagement of the visitor on the nbn website for premises Example: Low.
            refresh_date (datetime.datetime | Unset): Date and time where the intent, context, or score changed.
     """

    type_: SalesLeadIntentScoreType | Unset = UNSET
    content_category: str | Unset = UNSET
    score: SalesLeadIntentScoreScore | Unset = UNSET
    refresh_date: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        content_category = self.content_category

        score: str | Unset = UNSET
        if not isinstance(self.score, Unset):
            score = self.score


        refresh_date: str | Unset = UNSET
        if not isinstance(self.refresh_date, Unset):
            refresh_date = self.refresh_date.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if content_category is not UNSET:
            field_dict["contentCategory"] = content_category
        if score is not UNSET:
            field_dict["score"] = score
        if refresh_date is not UNSET:
            field_dict["refreshDate"] = refresh_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: SalesLeadIntentScoreType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_sales_lead_intent_score_type(_type_)




        content_category = d.pop("contentCategory", UNSET)

        _score = d.pop("score", UNSET)
        score: SalesLeadIntentScoreScore | Unset
        if isinstance(_score,  Unset):
            score = UNSET
        else:
            score = check_sales_lead_intent_score_score(_score)




        _refresh_date = d.pop("refreshDate", UNSET)
        refresh_date: datetime.datetime | Unset
        if isinstance(_refresh_date,  Unset):
            refresh_date = UNSET
        else:
            refresh_date = datetime.datetime.fromisoformat(_refresh_date)




        sales_lead_intent_score = cls(
            type_=type_,
            content_category=content_category,
            score=score,
            refresh_date=refresh_date,
        )


        sales_lead_intent_score.additional_properties = d
        return sales_lead_intent_score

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
