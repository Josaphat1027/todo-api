from app.core.exceptions import AppException
class ForbiddenException(AppException):
    def __init__(self, message: str = "Accès refusé à cette ressource.") -> None:
        super().__init__(
            message=message,
            code_status=403,
            code_error="FORBIDDEN",
        )
