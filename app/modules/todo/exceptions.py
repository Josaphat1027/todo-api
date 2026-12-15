from app.core.exceptions import AppException
class TodoNotFoundException(AppException):
    def __init__(self, message: str = "Todo introuvable.") -> None:
        super().__init__(message=message,
                         code_status=404,
                         code_error="TODO_NOT_FOUND")
        

