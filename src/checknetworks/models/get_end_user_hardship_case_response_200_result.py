from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hardship_case_contact_preference_type_1 import check_hardship_case_contact_preference_type_1
from ..models.hardship_case_contact_preference_type_1 import HardshipCaseContactPreferenceType1
from ..models.hardship_case_contact_preference_type_2_type_1 import check_hardship_case_contact_preference_type_2_type_1
from ..models.hardship_case_contact_preference_type_2_type_1 import HardshipCaseContactPreferenceType2Type1
from ..models.hardship_case_contact_preference_type_3_type_1 import check_hardship_case_contact_preference_type_3_type_1
from ..models.hardship_case_contact_preference_type_3_type_1 import HardshipCaseContactPreferenceType3Type1
from ..models.hardship_case_end_reason_type_1 import check_hardship_case_end_reason_type_1
from ..models.hardship_case_end_reason_type_1 import HardshipCaseEndReasonType1
from ..models.hardship_case_end_reason_type_2_type_1 import check_hardship_case_end_reason_type_2_type_1
from ..models.hardship_case_end_reason_type_2_type_1 import HardshipCaseEndReasonType2Type1
from ..models.hardship_case_end_reason_type_3_type_1 import check_hardship_case_end_reason_type_3_type_1
from ..models.hardship_case_end_reason_type_3_type_1 import HardshipCaseEndReasonType3Type1
from ..models.hardship_case_status import check_hardship_case_status
from ..models.hardship_case_status import HardshipCaseStatus
from ..models.hardship_case_type import check_hardship_case_type
from ..models.hardship_case_type import HardshipCaseType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.hardship_case_instalments_item import HardshipCaseInstalmentsItem
  from ..models.hardship_contact import HardshipContact
  from ..models.hardship_credit_action_steps import HardshipCreditActionSteps
  from ..models.hardship_notice import HardshipNotice
  from ..models.hardship_offer import HardshipOffer
  from ..models.hardship_review import HardshipReview





T = TypeVar("T", bound="GetEndUserHardshipCaseResponse200Result")



@_attrs_define
class GetEndUserHardshipCaseResponse200Result:
    """ 
        Attributes:
            id (UUID): The case's public id, as `/end-users/{endUser}/hardship/{caseId}` takes it.
            type_ (HardshipCaseType):
            end_user (str):
            status (HardshipCaseStatus): `proposed` is an application under assessment. `offered` is one you approved,
                waiting for the end user to accept or decline your offer. `active` is an arrangement in force.
            options (list[str]): The assistance agreed, from the options you offer at `/retail/hardship-options`.
            reference (str | Unset): The reference in every notice we send the end user about the case. Example:
                FH-3F9A12C7.
            end_user_name (None | str | Unset):
            pause_autopay (bool | Unset): Whether automatic payments are paused while the case is open.
            opened_at (datetime.datetime | None | Unset):
            starts_on (datetime.date | None | Unset):
            review_on (datetime.date | None | Unset):
            ends_on (datetime.date | None | Unset):
            assessment_due_at (datetime.datetime | None | Unset): The deadline to assess an application. It counts business
                days on your calendar.
            assessed_at (datetime.datetime | None | Unset):
            closed_at (datetime.datetime | None | Unset):
            closed_reason (None | str | Unset): Why it was declined or closed. The end user is told the reason for a
                decline.
            end_reason (HardshipCaseEndReasonType1 | HardshipCaseEndReasonType2Type1 | HardshipCaseEndReasonType3Type1 |
                None | Unset): How the arrangement ended. `not_kept` is one you ended that way, or that passed its end date with
                an instalment unpaid. You must then take the steps in `creditAction` before you restrict, suspend or disconnect
                them.
            reason (None | str | Unset):
            notes (None | str | Unset):
            contact_preference (HardshipCaseContactPreferenceType1 | HardshipCaseContactPreferenceType2Type1 |
                HardshipCaseContactPreferenceType3Type1 | None | Unset): How the end user would like to be contacted about the
                case. Null when they didn't say, or when it is not to be used. If they have a safety record, contact them the
                way agreed in it.
            contact_time (None | str | Unset): A good time to contact them, in their words. Example: Weekday mornings.
            instalment_amount (None | str | Unset): Each instalment, when they are all the same amount.
            instalment_count (int | None | Unset):
            relief_amount (None | str | Unset): Fee or debt relief agreed.
            instalments (list[HardshipCaseInstalmentsItem] | Unset): The instalments of the terms in force, in date order.
            offer (HardshipOffer | None | Unset): The offer waiting for the end user's answer, if there is one.
            review (HardshipReview | None | Unset): The latest review of the arrangement, if there has been one.
            currency (str | Unset):  Example: AUD.
            offers (list[HardshipOffer] | Unset): Newest first.
            contacts (list[HardshipContact] | Unset): Newest first.
            notices (list[HardshipNotice] | Unset): Newest first.
            reviews (list[HardshipReview] | Unset): Newest first.
            credit_action (HardshipCreditActionSteps | None | Unset): The steps before credit action, on an arrangement that
                ended as `not_kept` while no other case is open. Otherwise null.
     """

    id: UUID
    type_: HardshipCaseType
    end_user: str
    status: HardshipCaseStatus
    options: list[str]
    reference: str | Unset = UNSET
    end_user_name: None | str | Unset = UNSET
    pause_autopay: bool | Unset = UNSET
    opened_at: datetime.datetime | None | Unset = UNSET
    starts_on: datetime.date | None | Unset = UNSET
    review_on: datetime.date | None | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    assessment_due_at: datetime.datetime | None | Unset = UNSET
    assessed_at: datetime.datetime | None | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    closed_reason: None | str | Unset = UNSET
    end_reason: HardshipCaseEndReasonType1 | HardshipCaseEndReasonType2Type1 | HardshipCaseEndReasonType3Type1 | None | Unset = UNSET
    reason: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    contact_preference: HardshipCaseContactPreferenceType1 | HardshipCaseContactPreferenceType2Type1 | HardshipCaseContactPreferenceType3Type1 | None | Unset = UNSET
    contact_time: None | str | Unset = UNSET
    instalment_amount: None | str | Unset = UNSET
    instalment_count: int | None | Unset = UNSET
    relief_amount: None | str | Unset = UNSET
    instalments: list[HardshipCaseInstalmentsItem] | Unset = UNSET
    offer: HardshipOffer | None | Unset = UNSET
    review: HardshipReview | None | Unset = UNSET
    currency: str | Unset = UNSET
    offers: list[HardshipOffer] | Unset = UNSET
    contacts: list[HardshipContact] | Unset = UNSET
    notices: list[HardshipNotice] | Unset = UNSET
    reviews: list[HardshipReview] | Unset = UNSET
    credit_action: HardshipCreditActionSteps | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.hardship_case_instalments_item import HardshipCaseInstalmentsItem # noqa: PLC0415
        from ..models.hardship_contact import HardshipContact # noqa: PLC0415
        from ..models.hardship_credit_action_steps import HardshipCreditActionSteps # noqa: PLC0415
        from ..models.hardship_notice import HardshipNotice # noqa: PLC0415
        from ..models.hardship_offer import HardshipOffer # noqa: PLC0415
        from ..models.hardship_review import HardshipReview # noqa: PLC0415
        id = str(self.id)

        type_: str = self.type_

        end_user = self.end_user

        status: str = self.status

        options = self.options



        reference = self.reference

        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name

        pause_autopay = self.pause_autopay

        opened_at: None | str | Unset
        if isinstance(self.opened_at, Unset):
            opened_at = UNSET
        elif isinstance(self.opened_at, datetime.datetime):
            opened_at = self.opened_at.isoformat()
        else:
            opened_at = self.opened_at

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

        assessment_due_at: None | str | Unset
        if isinstance(self.assessment_due_at, Unset):
            assessment_due_at = UNSET
        elif isinstance(self.assessment_due_at, datetime.datetime):
            assessment_due_at = self.assessment_due_at.isoformat()
        else:
            assessment_due_at = self.assessment_due_at

        assessed_at: None | str | Unset
        if isinstance(self.assessed_at, Unset):
            assessed_at = UNSET
        elif isinstance(self.assessed_at, datetime.datetime):
            assessed_at = self.assessed_at.isoformat()
        else:
            assessed_at = self.assessed_at

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        closed_reason: None | str | Unset
        if isinstance(self.closed_reason, Unset):
            closed_reason = UNSET
        else:
            closed_reason = self.closed_reason

        end_reason: None | str | Unset
        if isinstance(self.end_reason, Unset):
            end_reason = UNSET
        elif isinstance(self.end_reason, str):
            end_reason = self.end_reason
        elif isinstance(self.end_reason, str):
            end_reason = self.end_reason
        elif isinstance(self.end_reason, str):
            end_reason = self.end_reason
        else:
            end_reason = self.end_reason

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        contact_preference: None | str | Unset
        if isinstance(self.contact_preference, Unset):
            contact_preference = UNSET
        elif isinstance(self.contact_preference, str):
            contact_preference = self.contact_preference
        elif isinstance(self.contact_preference, str):
            contact_preference = self.contact_preference
        elif isinstance(self.contact_preference, str):
            contact_preference = self.contact_preference
        else:
            contact_preference = self.contact_preference

        contact_time: None | str | Unset
        if isinstance(self.contact_time, Unset):
            contact_time = UNSET
        else:
            contact_time = self.contact_time

        instalment_amount: None | str | Unset
        if isinstance(self.instalment_amount, Unset):
            instalment_amount = UNSET
        else:
            instalment_amount = self.instalment_amount

        instalment_count: int | None | Unset
        if isinstance(self.instalment_count, Unset):
            instalment_count = UNSET
        else:
            instalment_count = self.instalment_count

        relief_amount: None | str | Unset
        if isinstance(self.relief_amount, Unset):
            relief_amount = UNSET
        else:
            relief_amount = self.relief_amount

        instalments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.instalments, Unset):
            instalments = []
            for instalments_item_data in self.instalments:
                instalments_item = instalments_item_data.to_dict()
                instalments.append(instalments_item)



        offer: dict[str, Any] | None | Unset
        if isinstance(self.offer, Unset):
            offer = UNSET
        elif isinstance(self.offer, HardshipOffer):
            offer = self.offer.to_dict()
        else:
            offer = self.offer

        review: dict[str, Any] | None | Unset
        if isinstance(self.review, Unset):
            review = UNSET
        elif isinstance(self.review, HardshipReview):
            review = self.review.to_dict()
        else:
            review = self.review

        currency = self.currency

        offers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.offers, Unset):
            offers = []
            for offers_item_data in self.offers:
                offers_item = offers_item_data.to_dict()
                offers.append(offers_item)



        contacts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.contacts, Unset):
            contacts = []
            for contacts_item_data in self.contacts:
                contacts_item = contacts_item_data.to_dict()
                contacts.append(contacts_item)



        notices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.notices, Unset):
            notices = []
            for notices_item_data in self.notices:
                notices_item = notices_item_data.to_dict()
                notices.append(notices_item)



        reviews: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reviews, Unset):
            reviews = []
            for reviews_item_data in self.reviews:
                reviews_item = reviews_item_data.to_dict()
                reviews.append(reviews_item)



        credit_action: dict[str, Any] | None | Unset
        if isinstance(self.credit_action, Unset):
            credit_action = UNSET
        elif isinstance(self.credit_action, HardshipCreditActionSteps):
            credit_action = self.credit_action.to_dict()
        else:
            credit_action = self.credit_action


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "endUser": end_user,
            "status": status,
            "options": options,
        })
        if reference is not UNSET:
            field_dict["reference"] = reference
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name
        if pause_autopay is not UNSET:
            field_dict["pauseAutopay"] = pause_autopay
        if opened_at is not UNSET:
            field_dict["openedAt"] = opened_at
        if starts_on is not UNSET:
            field_dict["startsOn"] = starts_on
        if review_on is not UNSET:
            field_dict["reviewOn"] = review_on
        if ends_on is not UNSET:
            field_dict["endsOn"] = ends_on
        if assessment_due_at is not UNSET:
            field_dict["assessmentDueAt"] = assessment_due_at
        if assessed_at is not UNSET:
            field_dict["assessedAt"] = assessed_at
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at
        if closed_reason is not UNSET:
            field_dict["closedReason"] = closed_reason
        if end_reason is not UNSET:
            field_dict["endReason"] = end_reason
        if reason is not UNSET:
            field_dict["reason"] = reason
        if notes is not UNSET:
            field_dict["notes"] = notes
        if contact_preference is not UNSET:
            field_dict["contactPreference"] = contact_preference
        if contact_time is not UNSET:
            field_dict["contactTime"] = contact_time
        if instalment_amount is not UNSET:
            field_dict["instalmentAmount"] = instalment_amount
        if instalment_count is not UNSET:
            field_dict["instalmentCount"] = instalment_count
        if relief_amount is not UNSET:
            field_dict["reliefAmount"] = relief_amount
        if instalments is not UNSET:
            field_dict["instalments"] = instalments
        if offer is not UNSET:
            field_dict["offer"] = offer
        if review is not UNSET:
            field_dict["review"] = review
        if currency is not UNSET:
            field_dict["currency"] = currency
        if offers is not UNSET:
            field_dict["offers"] = offers
        if contacts is not UNSET:
            field_dict["contacts"] = contacts
        if notices is not UNSET:
            field_dict["notices"] = notices
        if reviews is not UNSET:
            field_dict["reviews"] = reviews
        if credit_action is not UNSET:
            field_dict["creditAction"] = credit_action

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hardship_case_instalments_item import HardshipCaseInstalmentsItem # noqa: PLC0415
        from ..models.hardship_contact import HardshipContact # noqa: PLC0415
        from ..models.hardship_credit_action_steps import HardshipCreditActionSteps # noqa: PLC0415
        from ..models.hardship_notice import HardshipNotice # noqa: PLC0415
        from ..models.hardship_offer import HardshipOffer # noqa: PLC0415
        from ..models.hardship_review import HardshipReview # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        type_ = check_hardship_case_type(d.pop("type"))




        end_user = d.pop("endUser")

        status = check_hardship_case_status(d.pop("status"))




        options = cast(list[str], d.pop("options"))


        reference = d.pop("reference", UNSET)

        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


        pause_autopay = d.pop("pauseAutopay", UNSET)

        def _parse_opened_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                opened_at_type_0 = datetime.datetime.fromisoformat(data)



                return opened_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        opened_at = _parse_opened_at(d.pop("openedAt", UNSET))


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


        def _parse_assessment_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessment_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return assessment_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        assessment_due_at = _parse_assessment_due_at(d.pop("assessmentDueAt", UNSET))


        def _parse_assessed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessed_at_type_0 = datetime.datetime.fromisoformat(data)



                return assessed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        assessed_at = _parse_assessed_at(d.pop("assessedAt", UNSET))


        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closedAt", UNSET))


        def _parse_closed_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        closed_reason = _parse_closed_reason(d.pop("closedReason", UNSET))


        def _parse_end_reason(data: object) -> HardshipCaseEndReasonType1 | HardshipCaseEndReasonType2Type1 | HardshipCaseEndReasonType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_reason_type_1 = check_hardship_case_end_reason_type_1(data)



                return end_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_reason_type_2_type_1 = check_hardship_case_end_reason_type_2_type_1(data)



                return end_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_reason_type_3_type_1 = check_hardship_case_end_reason_type_3_type_1(data)



                return end_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipCaseEndReasonType1 | HardshipCaseEndReasonType2Type1 | HardshipCaseEndReasonType3Type1 | None | Unset, data)

        end_reason = _parse_end_reason(d.pop("endReason", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_contact_preference(data: object) -> HardshipCaseContactPreferenceType1 | HardshipCaseContactPreferenceType2Type1 | HardshipCaseContactPreferenceType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_preference_type_1 = check_hardship_case_contact_preference_type_1(data)



                return contact_preference_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_preference_type_2_type_1 = check_hardship_case_contact_preference_type_2_type_1(data)



                return contact_preference_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_preference_type_3_type_1 = check_hardship_case_contact_preference_type_3_type_1(data)



                return contact_preference_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipCaseContactPreferenceType1 | HardshipCaseContactPreferenceType2Type1 | HardshipCaseContactPreferenceType3Type1 | None | Unset, data)

        contact_preference = _parse_contact_preference(d.pop("contactPreference", UNSET))


        def _parse_contact_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_time = _parse_contact_time(d.pop("contactTime", UNSET))


        def _parse_instalment_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instalment_amount = _parse_instalment_amount(d.pop("instalmentAmount", UNSET))


        def _parse_instalment_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        instalment_count = _parse_instalment_count(d.pop("instalmentCount", UNSET))


        def _parse_relief_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relief_amount = _parse_relief_amount(d.pop("reliefAmount", UNSET))


        _instalments = d.pop("instalments", UNSET)
        instalments: list[HardshipCaseInstalmentsItem] | Unset = UNSET
        if _instalments is not UNSET:
            instalments = []
            for instalments_item_data in _instalments:
                instalments_item = HardshipCaseInstalmentsItem.from_dict(instalments_item_data)



                instalments.append(instalments_item)


        def _parse_offer(data: object) -> HardshipOffer | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                offer_type_0 = HardshipOffer.from_dict(data)



                return offer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipOffer | None | Unset, data)

        offer = _parse_offer(d.pop("offer", UNSET))


        def _parse_review(data: object) -> HardshipReview | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                review_type_0 = HardshipReview.from_dict(data)



                return review_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipReview | None | Unset, data)

        review = _parse_review(d.pop("review", UNSET))


        currency = d.pop("currency", UNSET)

        _offers = d.pop("offers", UNSET)
        offers: list[HardshipOffer] | Unset = UNSET
        if _offers is not UNSET:
            offers = []
            for offers_item_data in _offers:
                offers_item = HardshipOffer.from_dict(offers_item_data)



                offers.append(offers_item)


        _contacts = d.pop("contacts", UNSET)
        contacts: list[HardshipContact] | Unset = UNSET
        if _contacts is not UNSET:
            contacts = []
            for contacts_item_data in _contacts:
                contacts_item = HardshipContact.from_dict(contacts_item_data)



                contacts.append(contacts_item)


        _notices = d.pop("notices", UNSET)
        notices: list[HardshipNotice] | Unset = UNSET
        if _notices is not UNSET:
            notices = []
            for notices_item_data in _notices:
                notices_item = HardshipNotice.from_dict(notices_item_data)



                notices.append(notices_item)


        _reviews = d.pop("reviews", UNSET)
        reviews: list[HardshipReview] | Unset = UNSET
        if _reviews is not UNSET:
            reviews = []
            for reviews_item_data in _reviews:
                reviews_item = HardshipReview.from_dict(reviews_item_data)



                reviews.append(reviews_item)


        def _parse_credit_action(data: object) -> HardshipCreditActionSteps | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credit_action_type_0 = HardshipCreditActionSteps.from_dict(data)



                return credit_action_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HardshipCreditActionSteps | None | Unset, data)

        credit_action = _parse_credit_action(d.pop("creditAction", UNSET))


        get_end_user_hardship_case_response_200_result = cls(
            id=id,
            type_=type_,
            end_user=end_user,
            status=status,
            options=options,
            reference=reference,
            end_user_name=end_user_name,
            pause_autopay=pause_autopay,
            opened_at=opened_at,
            starts_on=starts_on,
            review_on=review_on,
            ends_on=ends_on,
            assessment_due_at=assessment_due_at,
            assessed_at=assessed_at,
            closed_at=closed_at,
            closed_reason=closed_reason,
            end_reason=end_reason,
            reason=reason,
            notes=notes,
            contact_preference=contact_preference,
            contact_time=contact_time,
            instalment_amount=instalment_amount,
            instalment_count=instalment_count,
            relief_amount=relief_amount,
            instalments=instalments,
            offer=offer,
            review=review,
            currency=currency,
            offers=offers,
            contacts=contacts,
            notices=notices,
            reviews=reviews,
            credit_action=credit_action,
        )


        get_end_user_hardship_case_response_200_result.additional_properties = d
        return get_end_user_hardship_case_response_200_result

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
