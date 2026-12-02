from typing import Literal

CheckTransitAsnProofResponse200ResultOutcome = Literal['expired', 'replaced', 'tries', 'unsent', 'used', 'verified', 'wrong']

CHECK_TRANSIT_ASN_PROOF_RESPONSE_200_RESULT_OUTCOME_VALUES: set[CheckTransitAsnProofResponse200ResultOutcome] = { 'expired', 'replaced', 'tries', 'unsent', 'used', 'verified', 'wrong',  }

def check_check_transit_asn_proof_response_200_result_outcome(value: str) -> CheckTransitAsnProofResponse200ResultOutcome:
    if value in CHECK_TRANSIT_ASN_PROOF_RESPONSE_200_RESULT_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHECK_TRANSIT_ASN_PROOF_RESPONSE_200_RESULT_OUTCOME_VALUES!r}")
