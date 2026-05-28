"""Package-specific errors."""


class DataCurlError(Exception):
    """Base error for all library exceptions."""


class CurlExecutionError(DataCurlError):
    """Raised when curl exits with a non-zero code."""

    def __init__(self, message: str, exit_code: int, stderr: str = "") -> None:
        super().__init__(message)
        self.exit_code = exit_code
        self.stderr = stderr


class InvalidResponseError(DataCurlError):
    """Raised when response content cannot be processed."""
