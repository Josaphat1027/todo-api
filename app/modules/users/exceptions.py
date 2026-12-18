from app.core.exceptions import AppException

class EmailAlreadyExistsException(AppException):
    def __init__(self, message: str = "Cette adresse e-mail est déjà utilisée.") -> None:
        super().__init__(
            message=message,
            code_status=409,
            code_error="EMAIL_ALREADY_EXISTS",
        )


class InvalidCredentialsException(AppException):
    def __init__(self, message: str = "Identifiants invalides.") -> None:
        super().__init__(
            message=message,
            code_status=401,
            code_error="INVALID_CREDENTIALS",
        )




class InvalidTokenException(AppException):
    def __init__(self, message: str = "Token invalide.") -> None:
        super().__init__(
            message=message,
            code_status=401,
            code_error="INVALID_TOKEN",
        )


class ExpiredTokenException(AppException):
    def __init__(self, message: str = "Le token a expiré.") -> None:
        super().__init__(
            message=message,
            code_status=401,
            code_error="EXPIRED_TOKEN",
        )

class UserNotFoundException(AppException):
     def __init__(self, message: str = "Utilisateur non trouvé") -> None:
            super().__init__(
                message=message,
                code_status=404,
                code_error="USER_NOT_FOUND",
            )