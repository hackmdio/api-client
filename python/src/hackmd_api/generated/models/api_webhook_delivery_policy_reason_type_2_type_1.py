from enum import StrEnum


class ApiWebhookDeliveryPolicyReasonType2Type1(StrEnum):
    POLICY_VIOLATION = "policy_violation"
    SUSPICIOUS_PATTERN = "suspicious_pattern"
    UNSAFE_DESTINATION = "unsafe_destination"

    def __str__(self) -> str:
        return str(self.value)
