from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.end_user_credit_review import EndUserCreditReview





T = TypeVar("T", bound="ListEndUserSafetyCreditReviewsResponse200Result")



@_attrs_define
class ListEndUserSafetyCreditReviewsResponse200Result:
    """ 
        Attributes:
            needed (bool): Whether a review is needed now. While it is, they get no payment reminders and you can't suspend
                them.
            overdue_invoices (list[str]): The numbers of the overdue invoices a review made now would cover. Empty when none
                is needed.
            reviews (list[EndUserCreditReview]):
     """

    needed: bool
    overdue_invoices: list[str]
    reviews: list[EndUserCreditReview]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_credit_review import EndUserCreditReview # noqa: PLC0415
        needed = self.needed

        overdue_invoices = self.overdue_invoices



        reviews = []
        for reviews_item_data in self.reviews:
            reviews_item = reviews_item_data.to_dict()
            reviews.append(reviews_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "needed": needed,
            "overdueInvoices": overdue_invoices,
            "reviews": reviews,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_credit_review import EndUserCreditReview # noqa: PLC0415
        d = dict(src_dict)
        needed = d.pop("needed")

        overdue_invoices = cast(list[str], d.pop("overdueInvoices"))


        reviews = []
        _reviews = d.pop("reviews")
        for reviews_item_data in (_reviews):
            reviews_item = EndUserCreditReview.from_dict(reviews_item_data)



            reviews.append(reviews_item)


        list_end_user_safety_credit_reviews_response_200_result = cls(
            needed=needed,
            overdue_invoices=overdue_invoices,
            reviews=reviews,
        )


        list_end_user_safety_credit_reviews_response_200_result.additional_properties = d
        return list_end_user_safety_credit_reviews_response_200_result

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
