from fastapi import Request
from fastapi.responses import JSONResponse


class AppException(Exception):
    """Exceção base para erros de domínio da aplicação."""

    def __init__(self, message: str, status_code: int = 400) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code


async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:  # type: ignore[override]
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message},
    )
