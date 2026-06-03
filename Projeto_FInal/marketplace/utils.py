import uuid


def gerar_id() -> str:
    return str(uuid.uuid4())[:8]
