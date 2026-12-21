from enum import IntEnum, unique


@unique
class ErrorCode(IntEnum):
    """ResearchFlow 统一业务状态码。"""

    # 成功
    SUCCESS = 0

    # 通用错误：1 ~ 999
    INVALID_PARAMS = 100
    ROUTE_NOT_FOUND = 101
    METHOD_NOT_ALLOWED = 102
    HTTP_ERROR = 103
    
    # 论文模块：1000 ~ 1999
    PAPER_NOT_FOUND = 1001

    # 知识库模块：2000 ~ 2999
    KNOWLEDGE_BASE_NOT_FOUND = 2001
    
    # 系统错误：9000 ~ 9999
    INTERNAL_ERROR = 9000