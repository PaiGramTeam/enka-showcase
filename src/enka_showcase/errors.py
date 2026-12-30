class EnkaException(Exception):
    """Base class for showcase and transport errors."""


class NetworkError(EnkaException):
    """Base class for exceptions due to networking errors."""


class TimedOut(NetworkError):
    """Raised when a request took too long to finish."""


class EnkaError(EnkaException):
    """An Enka failure with a stable code and no upstream message or body."""

    code = "unexpected_status"

    def __init__(self, status_code: int | None = None) -> None:
        self.status_code = status_code
        super().__init__(f"Enka request failed ({self.code})")


class EnkaInvalidUID(EnkaError):
    code = "wrong_uid"


class EnkaPlayerNotFound(EnkaError):
    code = "not_found"


class EnkaProfileUnavailable(EnkaError):
    code = "profile_unavailable"


class EnkaMaintenance(EnkaError):
    code = "maintenance"


class EnkaRateLimited(EnkaError):
    code = "rate_limited"


class EnkaUpstreamBusy(EnkaRateLimited):
    code = "upstream_busy"


class EnkaUpstreamError(EnkaError):
    code = "upstream_fail"


class EnkaUnavailable(EnkaError):
    code = "unavailable"


class EnkaUpstreamTimeout(EnkaError):
    code = "upstream_timeout"


class EnkaInvalidResponse(EnkaError):
    code = "invalid_response"
