def search(query: str) -> str:
    """
    调用 RAG System 获取上下文
    通过 import 方式调用 rag-system 的 retrieve_with_debug
    返回 context 字符串
    """
    try:
        from rag_system import retrieve_with_debug
        context, debug_info = retrieve_with_debug(query)
        return context
    except ImportError:
        return ""
