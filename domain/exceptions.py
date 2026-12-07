class PenguinAppError(Exception):
    def __init__(self,message:str):
        super().__init__(message)
        self.__message=message

    def get_message(self) -> str:
        return self.__message

    def __str__(self) -> str:
        return self.__message

class ValidationError(PenguinAppError):
    """Raised when a Penguin has invalid or missing attributes."""
    pass


class RepositoryError(PenguinAppError):
    """Raised when a file cannot be found, read, or written."""
    pass


class ServiceError(PenguinAppError):
    """Raised when a user command has bad arguments (e.g. nonexistent column, non-numeric filter)."""
    pass