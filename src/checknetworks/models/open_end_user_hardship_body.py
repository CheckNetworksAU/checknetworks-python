from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.open_end_user_hardship_body_accepted_method_type_1 import check_open_end_user_hardship_body_accepted_method_type_1
from ..models.open_end_user_hardship_body_accepted_method_type_1 import OpenEndUserHardshipBodyAcceptedMethodType1
from ..models.open_end_user_hardship_body_accepted_method_type_2_type_1 import check_open_end_user_hardship_body_accepted_method_type_2_type_1
from ..models.open_end_user_hardship_body_accepted_method_type_2_type_1 import OpenEndUserHardshipBodyAcceptedMethodType2Type1
from ..models.open_end_user_hardship_body_accepted_method_type_3_type_1 import check_open_end_user_hardship_body_accepted_method_type_3_type_1
from ..models.open_end_user_hardship_body_accepted_method_type_3_type_1 import OpenEndUserHardshipBodyAcceptedMethodType3Type1
from ..models.open_end_user_hardship_body_contact_preference_type_1 import check_open_end_user_hardship_body_contact_preference_type_1
from ..models.open_end_user_hardship_body_contact_preference_type_1 import OpenEndUserHardshipBodyContactPreferenceType1
from ..models.open_end_user_hardship_body_contact_preference_type_2_type_1 import check_open_end_user_hardship_body_contact_preference_type_2_type_1
from ..models.open_end_user_hardship_body_contact_preference_type_2_type_1 import OpenEndUserHardshipBodyContactPreferenceType2Type1
from ..models.open_end_user_hardship_body_contact_preference_type_3_type_1 import check_open_end_user_hardship_body_contact_preference_type_3_type_1
from ..models.open_end_user_hardship_body_contact_preference_type_3_type_1 import OpenEndUserHardshipBodyContactPreferenceType3Type1
from ..models.open_end_user_hardship_body_status import check_open_end_user_hardship_body_status
from ..models.open_end_user_hardship_body_status import OpenEndUserHardshipBodyStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.hardship_terms_input_instalments_type_0_item import HardshipTermsInputInstalmentsType0Item





T = TypeVar("T", bound="OpenEndUserHardshipBody")



@_attrs_define
class OpenEndUserHardshipBody:
    """ 
        Attributes:
            options (list[str]): From the options you offer at `/retail/hardship-options`.
            status (OpenEndUserHardshipBodyStatus):
            instalments (list[HardshipTermsInputInstalmentsType0Item] | None | Unset): Needed with `payment_plan`, in date
                order, one per date. With `payment_extension` alone, send one: the new date and the amount due on it.
            relief_amount (None | str | Unset): Dollar string. Needed with `fee_debt_relief`.
            review_on (datetime.date | None | Unset):
            ends_on (datetime.date | None | Unset): The last instalment's date when left out.
            pause_autopay (bool | Unset):  Default: True.
            accepted_on (datetime.date | None | Unset): Needed with `active`. The day the end user agreed.
            accepted_method (None | OpenEndUserHardshipBodyAcceptedMethodType1 |
                OpenEndUserHardshipBodyAcceptedMethodType2Type1 | OpenEndUserHardshipBodyAcceptedMethodType3Type1 | Unset):
                Needed with `active`. How they told you.
            reason (None | str | Unset):
            notes (None | str | Unset):
            contact_preference (None | OpenEndUserHardshipBodyContactPreferenceType1 |
                OpenEndUserHardshipBodyContactPreferenceType2Type1 | OpenEndUserHardshipBodyContactPreferenceType3Type1 |
                Unset): How the end user would like to be contacted about the case. It changes no contact detail on file.
            contact_time (None | str | Unset): A good time to contact them.
     """

    options: list[str]
    status: OpenEndUserHardshipBodyStatus
    instalments: list[HardshipTermsInputInstalmentsType0Item] | None | Unset = UNSET
    relief_amount: None | str | Unset = UNSET
    review_on: datetime.date | None | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    pause_autopay: bool | Unset = True
    accepted_on: datetime.date | None | Unset = UNSET
    accepted_method: None | OpenEndUserHardshipBodyAcceptedMethodType1 | OpenEndUserHardshipBodyAcceptedMethodType2Type1 | OpenEndUserHardshipBodyAcceptedMethodType3Type1 | Unset = UNSET
    reason: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    contact_preference: None | OpenEndUserHardshipBodyContactPreferenceType1 | OpenEndUserHardshipBodyContactPreferenceType2Type1 | OpenEndUserHardshipBodyContactPreferenceType3Type1 | Unset = UNSET
    contact_time: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.hardship_terms_input_instalments_type_0_item import HardshipTermsInputInstalmentsType0Item # noqa: PLC0415
        options = self.options



        status: str = self.status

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

        accepted_on: None | str | Unset
        if isinstance(self.accepted_on, Unset):
            accepted_on = UNSET
        elif isinstance(self.accepted_on, datetime.date):
            accepted_on = self.accepted_on.isoformat()
        else:
            accepted_on = self.accepted_on

        accepted_method: None | str | Unset
        if isinstance(self.accepted_method, Unset):
            accepted_method = UNSET
        elif isinstance(self.accepted_method, str):
            accepted_method = self.accepted_method
        elif isinstance(self.accepted_method, str):
            accepted_method = self.accepted_method
        elif isinstance(self.accepted_method, str):
            accepted_method = self.accepted_method
        else:
            accepted_method = self.accepted_method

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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "options": options,
            "status": status,
        })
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
        if accepted_on is not UNSET:
            field_dict["acceptedOn"] = accepted_on
        if accepted_method is not UNSET:
            field_dict["acceptedMethod"] = accepted_method
        if reason is not UNSET:
            field_dict["reason"] = reason
        if notes is not UNSET:
            field_dict["notes"] = notes
        if contact_preference is not UNSET:
            field_dict["contactPreference"] = contact_preference
        if contact_time is not UNSET:
            field_dict["contactTime"] = contact_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.hardship_terms_input_instalments_type_0_item import HardshipTermsInputInstalmentsType0Item # noqa: PLC0415
        d = dict(src_dict)
        options = cast(list[str], d.pop("options"))


        status = check_open_end_user_hardship_body_status(d.pop("status"))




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

        def _parse_accepted_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_on_type_0 = datetime.date.fromisoformat(data)



                return accepted_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        accepted_on = _parse_accepted_on(d.pop("acceptedOn", UNSET))


        def _parse_accepted_method(data: object) -> None | OpenEndUserHardshipBodyAcceptedMethodType1 | OpenEndUserHardshipBodyAcceptedMethodType2Type1 | OpenEndUserHardshipBodyAcceptedMethodType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_method_type_1 = check_open_end_user_hardship_body_accepted_method_type_1(data)



                return accepted_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_method_type_2_type_1 = check_open_end_user_hardship_body_accepted_method_type_2_type_1(data)



                return accepted_method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_method_type_3_type_1 = check_open_end_user_hardship_body_accepted_method_type_3_type_1(data)



                return accepted_method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OpenEndUserHardshipBodyAcceptedMethodType1 | OpenEndUserHardshipBodyAcceptedMethodType2Type1 | OpenEndUserHardshipBodyAcceptedMethodType3Type1 | Unset, data)

        accepted_method = _parse_accepted_method(d.pop("acceptedMethod", UNSET))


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


        def _parse_contact_preference(data: object) -> None | OpenEndUserHardshipBodyContactPreferenceType1 | OpenEndUserHardshipBodyContactPreferenceType2Type1 | OpenEndUserHardshipBodyContactPreferenceType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_preference_type_1 = check_open_end_user_hardship_body_contact_preference_type_1(data)



                return contact_preference_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_preference_type_2_type_1 = check_open_end_user_hardship_body_contact_preference_type_2_type_1(data)



                return contact_preference_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_preference_type_3_type_1 = check_open_end_user_hardship_body_contact_preference_type_3_type_1(data)



                return contact_preference_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OpenEndUserHardshipBodyContactPreferenceType1 | OpenEndUserHardshipBodyContactPreferenceType2Type1 | OpenEndUserHardshipBodyContactPreferenceType3Type1 | Unset, data)

        contact_preference = _parse_contact_preference(d.pop("contactPreference", UNSET))


        def _parse_contact_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_time = _parse_contact_time(d.pop("contactTime", UNSET))


        open_end_user_hardship_body = cls(
            options=options,
            status=status,
            instalments=instalments,
            relief_amount=relief_amount,
            review_on=review_on,
            ends_on=ends_on,
            pause_autopay=pause_autopay,
            accepted_on=accepted_on,
            accepted_method=accepted_method,
            reason=reason,
            notes=notes,
            contact_preference=contact_preference,
            contact_time=contact_time,
        )


        open_end_user_hardship_body.additional_properties = d
        return open_end_user_hardship_body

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
