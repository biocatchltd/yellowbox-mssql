from functools import wraps

import sqlalchemy
from docker.models.containers import Container
from pytest import fixture
from yellowbox.containers import create_and_pull as _create_and_pull
from yellowbox.containers import is_removed


@fixture
def sqlalchemy_version():
    """Provide the installed SQLAlchemy version for tests that need to install it in containers"""
    return sqlalchemy.__version__


@fixture
def create_and_pull():
    """A wrapper around yellowbox's create_and_pull, to ensure that all created containers are removed"""
    created: list[tuple[Container, bool]] = []

    @wraps(_create_and_pull)
    def ret(*args, remove="auto", **kwargs):
        container = _create_and_pull(*args, **kwargs)
        if remove:
            created.append((container, remove is True))
        return container

    yield ret
    for c, force in created:
        if is_removed(c):
            continue
        if (
            not force
            and c.status not in ("created", "removing", "paused")
            and c.wait(timeout=1)["StatusCode"] != 0
        ):
            continue
        c.remove(force=True, v=True)
