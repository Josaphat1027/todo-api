class AppException(Exception):
    def __init__(
        self,
        message: str,
        code_status: int = 400,
        code_error: str = "APP_ERROR",
    ) -> None:
        super().__init__(message)
        self.message = message
        self.code_status = code_status
        self.code_error = code_error
        