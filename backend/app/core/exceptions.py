class AppException(Exception):
    """项目业务异常基类。"""

    def __init__(
        self,
        code: int,
        message: str,
        status_code: int = 400,
    ) -> None:
        self.code = code
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class PaperNotFoundError(AppException):
    """指定论文不存在。"""

    def __init__(self, paper_id: int) -> None:
        super().__init__(
            code=1001,
            message=f"论文 {paper_id} 不存在",
            status_code=404,
        )