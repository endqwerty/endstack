import logging

log = logging.getLogger(__name__)


def greet(name: str) -> str:
    log.info("greeting %s", name)
    return f"hello {name}"
