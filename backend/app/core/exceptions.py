from fastapi import status

from app.core.error_codes import ErrorCode


class AppException(Exception):
    """项目业务异常基类。"""

    def __init__(
        self,
        code: ErrorCode,
        message: str,
        status_code: int = status.HTTP_400_BAD_REQUEST,
    ) -> None:
        self.code = code
        self.message = message
        self.status_code = status_code

        super().__init__(message)


class PaperNotFoundError(AppException):
    """指定论文不存在。"""

    def __init__(self, paper_id: int) -> None:
        super().__init__(
            code=ErrorCode.PAPER_NOT_FOUND,
            message=f"论文 {paper_id} 不存在",
            status_code=status.HTTP_404_NOT_FOUND,
        )

class KnowledgeBaseNotFoundError(AppException):
    """指定知识库不存在。"""

    def __init__(self, knowledge_base_id: int) -> None:
        super().__init__(
            code=ErrorCode.KNOWLEDGE_BASE_NOT_FOUND,
            message=f"知识库 {knowledge_base_id} 不存在",
            status_code=status.HTTP_404_NOT_FOUND,
        )