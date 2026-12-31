from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.assess_end_user_hardship_body_decision import AssessEndUserHardshipBodyDecision
from ..models.assess_end_user_hardship_body_decision import check_assess_end_user_hardship_body_decision
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.hardship_terms_input_instalments_type_0_item import HardshipTermsInputInstalmentsType0Item





T = TypeVar("T", bound="AssessEndUserHardshipBody")



@_attrs_define
class AssessEndUserHardshipBody:
    """ 
        Attributes:
            decision (AssessEndUserHardshipBodyDecision):
            options (list[str] | Unset): From the options you offer at `/retail/hardship-options`.
            instalments (list[HardshipTermsInputInstalmentsType0Item] | None | Unset): Needed with `payment_plan`, in date
                order, one per date. With `payment_extension` alone, send one: the new date and the amount due on it.
            relief_amount (None | str | Unset): Dollar string. Needed with `fee_debt_relief`.
            review_on (datetime.date | None | Unset):
            ends_on (datetime.date | None | Unset): The last instalment's date when left out.
            pause_autopay (bool | Unset):  Default: True.
            reason (None | str | Unset): Needed with `decline`. The end user is told it.
            what_it_means (None | str | Unset): With `approve`, a short note, in plain text, on what the offer means for the
                end user. It goes in the email and shows with the offer in their portal.
     """

    decision: AssessEndUserHardshipBodyDecision
    options: list[str] | Unset = UNSET
    instalments: list[HardshipTermsInputInstalmentsType0Item] | None | Unset = UNSET
    relief_amount: None | str | Unset = UNSET
    review_on: datetime.date | None | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    pause_autopay: bool | Unset = True
    reason: None | str | Unset = UNSET
    what_it_means: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.hardship_terms_input_instalments_type_0_item import HardshipTermsInputInstalmentsType0Item # noqa: PLC0415
        decision: str = self.decision

        options: list[str] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options



        instalments: list[dict[str, Any]] | None | Unset
        if isinstance(self.instalments, Unset):
            instalments = UNSET
        elif isinstance(self.instalments, list):
            instalments = []
            for instalments_type_0_item_data in self.instalments:
                instalments_type_0_item = instalments_type_0_item_data.to_dict()
                instalments.append(instalments_type_0_item)


        else:
            instalments = self.instalments

        relief_amount: None | str | Unset
        if isinstance(self.relief_amount, Unset):
            relief_amount = UNSET
        else:
            relief_amount = self.relief_amount

        review_on: None | str | Unset
        if isinstance(self.review_on, Unset):
            review_on = UNSET
        elif isinstance(self.review_on, datetime.date):
            review_on = self.review_on.isoformat()
        else:
            review_on = self.review_on

        ends_on: None | str | Unset
        if isinstance(self.ends_on, Unset):
            ends_on = UNSET
        elif isinstance(self.ends_on, datetime.date):
            ends_on = self.ends_on.isoformat()
        else:
            ends_on = self.ends_on

        pause_autopay = self.pause_autopay

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        what_it_means: None | str | Unset
        if isinstance(self.what_it_means, Unset):
            what_it_means = UNSET
        else:
            what_it_means = self.what_it_means


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "decision": decision,
        })
        if options is not UNSET:
            field_dict["options"] = options
        if instalments is not UNSET:
            field_dict["instalments"] = instalments
        if relief_amount is not UNSET:
            field_dict["reliefAmount"] = relief_amount
        if review_on is not UNSET:
            field_dict["reviewOn"] = review_on
        if ends_on is not UNSET:
            field_dict["endsOn"] = ends_on
        if pause_autopay is not UNSET:
            field_dict["pauseAutopay"] = pause_autopay
        if reason is not UNSET:
            field_dict["reason"] = reason
        if what_it_means is not UNSET:
            field_dict["whatItMeans"] = what_it_means

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hardship_terms_input_instalments_type_0_item import HardshipTermsInputInstalmentsType0Item # noqa: PLC0415
        d = dict(src_dict)
        decision = check_assess_end_user_hardship_body_decision(d.pop("decision"))




        options = cast(list[str], d.pop("options", UNSET))


        def _parse_instalments(data: object) -> list[HardshipTermsInputInstalmentsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                instalments_type_0 = []
                _instalments_type_0 = data
                for instalments_type_0_item_data in (_instalments_type_0):
                    instalments_type_0_item = HardshipTermsInputInstalmentsType0Item.from_dict(instalments_type_0_item_data)



                    instalments_type_0.append(instalments_type_0_item)

                return instalments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[HardshipTermsInputInstalmentsType0Item] | None | Unset, data)

        instalments = _parse_instalments(d.pop("instalments", UNSET))


        def _parse_relief_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relief_amount = _parse_relief_amount(d.pop("reliefAmount", UNSET))


        def _parse_review_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                review_on_type_0 = datetime.date.fromisoformat(data)



                return review_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        review_on = _parse_review_on(d.pop("reviewOn", UNSET))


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


        pause_autopay = d.pop("pauseAutopay", UNSET)

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_what_it_means(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        what_it_means = _parse_what_it_means(d.pop("whatItMeans", UNSET))


        assess_end_user_hardship_body = cls(
            decision=decision,
            options=options,
            instalments=instalments,
            relief_amount=relief_amount,
            review_on=review_on,
            ends_on=ends_on,
            pause_autopay=pause_autopay,
            reason=reason,
            what_it_means=what_it_means,
        )


        assess_end_user_hardship_body.additional_properties = d
        return assess_end_user_hardship_body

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
