from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hardship_offer_answer_method_type_1 import check_hardship_offer_answer_method_type_1
from ..models.hardship_offer_answer_method_type_1 import HardshipOfferAnswerMethodType1
from ..models.hardship_offer_answer_method_type_2_type_1 import check_hardship_offer_answer_method_type_2_type_1
from ..models.hardship_offer_answer_method_type_2_type_1 import HardshipOfferAnswerMethodType2Type1
from ..models.hardship_offer_answer_method_type_3_type_1 import check_hardship_offer_answer_method_type_3_type_1
from ..models.hardship_offer_answer_method_type_3_type_1 import HardshipOfferAnswerMethodType3Type1
from ..models.hardship_offer_status import check_hardship_offer_status
from ..models.hardship_offer_status import HardshipOfferStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.hardship_offer_instalments_item import HardshipOfferInstalmentsItem





T = TypeVar("T", bound="HardshipOffer")



@_attrs_define
class HardshipOffer:
    """ Hardship assistance offered to an end user, and their answer. A change to an arrangement in force is another offer,
    so earlier terms stay on record.

        Attributes:
            version (int): 1 for the first offer on the case, then 2 and so on.
            status (HardshipOfferStatus): `open` waits for an answer. `accepted` has the terms in force. `withdrawn` is one
                you replaced or closed before an answer. `lapsed` had no answer in 10 business days. `superseded` was in force
                until a later offer was accepted.
            options (list[str]):
            pause_autopay (bool | Unset):
            instalments (list[HardshipOfferInstalmentsItem] | Unset):
            relief_amount (None | str | Unset):
            what_it_means (None | str | Unset): Your note to the end user on what the offer means for them. It is in the
                offer's email and shows with the offer in their portal.
            starts_on (datetime.date | None | Unset): The day the end user accepted. Null until they do.
            review_on (datetime.date | None | Unset):
            ends_on (datetime.date | None | Unset):
            offered_at (datetime.datetime | Unset):
            expires_at (datetime.datetime | None | Unset): When it lapses if not answered. Null on an arrangement recorded
                as already agreed.
            answered_on (datetime.date | None | Unset):
            answer_method (HardshipOfferAnswerMethodType1 | HardshipOfferAnswerMethodType2Type1 |
                HardshipOfferAnswerMethodType3Type1 | None | Unset): How they answered. `portal` is their own click in your end-
                user portal.
     """

    version: int
    status: HardshipOfferStatus
    options: list[str]
    pause_autopay: bool | Unset = UNSET
    instalments: list[HardshipOfferInstalmentsItem] | Unset = UNSET
    relief_amount: None | str | Unset = UNSET
    what_it_means: None | str | Unset = UNSET
    starts_on: datetime.date | None | Unset = UNSET
    review_on: datetime.date | None | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    offered_at: datetime.datetime | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    answered_on: datetime.date | None | Unset = UNSET
    answer_method: HardshipOfferAnswerMethodType1 | HardshipOfferAnswerMethodType2Type1 | HardshipOfferAnswerMethodType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.hardship_offer_instalments_item import HardshipOfferInstalmentsItem # noqa: PLC0415
        version = self.version

        status: str = self.status

        options = self.options



        pause_autopay = self.pause_autopay

        instalments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.instalments, Unset):
            instalments = []
            for instalments_item_data in self.instalments:
                instalments_item = instalments_item_data.to_dict()
                instalments.append(instalments_item)



        relief_amount: None | str | Unset
        if isinstance(self.relief_amount, Unset):
            relief_amount = UNSET
        else:
            relief_amount = self.relief_amount

        what_it_means: None | str | Unset
        if isinstance(self.what_it_means, Unset):
            what_it_means = UNSET
        else:
            what_it_means = self.what_it_means

        starts_on: None | str | Unset
        if isinstance(self.starts_on, Unset):
            starts_on = UNSET
        elif isinstance(self.starts_on, datetime.date):
            starts_on = self.starts_on.isoformat()
        else:
            starts_on = self.starts_on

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

        offered_at: str | Unset = UNSET
        if not isinstance(self.offered_at, Unset):
            offered_at = self.offered_at.isoformat()

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        answered_on: None | str | Unset
        if isinstance(self.answered_on, Unset):
            answered_on = UNSET
        elif isinstance(self.answered_on, datetime.date):
            answered_on = self.answered_on.isoformat()
        else:
            answered_on = self.answered_on

        answer_method: None | str | Unset
        if isinstance(self.answer_method, Unset):
            answer_method = UNSET
        elif isinstance(self.answer_method, str):
            answer_method = self.answer_method
        elif isinstance(self.answer_method, str):
            answer_method = self.answer_method
        elif isinstance(self.answer_method, str):
            answer_method = self.answer_method
        else:
            answer_method = self.answer_method


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "version": version,
            "status": status,
            "options": options,
        })
        if pause_autopay is not UNSET:
            field_dict["pauseAutopay"] = pause_autopay
        if instalments is not UNSET:
            field_dict["instalments"] = instalments
        if relief_amount is not UNSET:
            field_dict["reliefAmount"] = relief_amount
        if what_it_means is not UNSET:
            field_dict["whatItMeans"] = what_it_means
        if starts_on is not UNSET:
            field_dict["startsOn"] = starts_on
        if review_on is not UNSET:
            field_dict["reviewOn"] = review_on
        if ends_on is not UNSET:
            field_dict["endsOn"] = ends_on
        if offered_at is not UNSET:
            field_dict["offeredAt"] = offered_at
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if answered_on is not UNSET:
            field_dict["answeredOn"] = answered_on
        if answer_method is not UNSET:
            field_dict["answerMethod"] = answer_method

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hardship_offer_instalments_item import HardshipOfferInstalmentsItem # noqa: PLC0415
        d = dict(src_dict)
        version = d.pop("version")

        status = check_hardship_offer_status(d.pop("status"))




        options = cast(list[str], d.pop("options"))


        pause_autopay = d.pop("pauseAutopay", UNSET)

        _instalments = d.pop("instalments", UNSET)
        instalments: list[HardshipOfferInstalmentsItem] | Unset = UNSET
        if _instalments is not UNSET:
            instalments = []
            for instalments_item_data in _instalments:
                instalments_item = HardshipOfferInstalmentsItem.from_dict(instalments_item_data)



                instalments.append(instalments_item)


        def _parse_relief_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relief_amount = _parse_relief_amount(d.pop("reliefAmount", UNSET))


        def _parse_what_it_means(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        what_it_means = _parse_what_it_means(d.pop("whatItMeans", UNSET))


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


        _offered_at = d.pop("offeredAt", UNSET)
        offered_at: datetime.datetime | Unset
        if isinstance(_offered_at,  Unset):
            offered_at = UNSET
        else:
            offered_at = datetime.datetime.fromisoformat(_offered_at)




        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))


        def _parse_answered_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                answered_on_type_0 = datetime.date.fromisoformat(data)



                return answered_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        answered_on = _parse_answered_on(d.pop("answeredOn", UNSET))


        def _parse_answer_method(data: object) -> HardshipOfferAnswerMethodType1 | HardshipOfferAnswerMethodType2Type1 | HardshipOfferAnswerMethodType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                answer_method_type_1 = check_hardship_offer_answer_method_type_1(data)



                return answer_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                answer_method_type_2_type_1 = check_hardship_offer_answer_method_type_2_type_1(data)



                return answer_method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                answer_method_type_3_type_1 = check_hardship_offer_answer_method_type_3_type_1(data)



                return answer_method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipOfferAnswerMethodType1 | HardshipOfferAnswerMethodType2Type1 | HardshipOfferAnswerMethodType3Type1 | None | Unset, data)

        answer_method = _parse_answer_method(d.pop("answerMethod", UNSET))


        hardship_offer = cls(
            version=version,
            status=status,
            options=options,
            pause_autopay=pause_autopay,
            instalments=instalments,
            relief_amount=relief_amount,
            what_it_means=what_it_means,
            starts_on=starts_on,
            review_on=review_on,
            ends_on=ends_on,
            offered_at=offered_at,
            expires_at=expires_at,
            answered_on=answered_on,
            answer_method=answer_method,
        )


        hardship_offer.additional_properties = d
        return hardship_offer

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
