"""Generic generated settings module supporting all database backends."""

import os
from typing import Any


def _build_databases_setting() -> dict[str, Any]:
    engine = os.environ["DATABASE_ENGINE"]
    host = os.environ.get("DATABASE_HOST", "")
    name = os.environ.get("DATABASE_NAME", "")
    settings = {}

    for n, alias in enumerate(("default", "other"), start=1):
        settings[alias] = entry = {"ENGINE": engine}

        if not engine.endswith((".sqlite3", ".spatialite")):
            entry |= {
                "HOST": host,
                "NAME": "django" if n < 2 else f"django{n}",
                "USER": "django",
                "PASSWORD": "django",
            }

        if engine.endswith(".mysql"):
            entry["TEST"] = {"CHARSET": "utf8mb4"}

        if engine.endswith(".oracle"):
            entry |= {
                "NAME": name,
                "TEST": {
                    "USER": f"{alias}_test",
                    "TBLSPACE": f"{alias}_test_tbls",
                    "TBLSPACE_TMP": f"{alias}_test_tbls_tmp",
                },
            }

        if "mariadb" in host:
            entry["OPTIONS"] = {"read_default_file": "/django/mariadb-client.cnf"}

    return settings


CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
    },
    "pymemcache": {
        "BACKEND": "django.core.cache.backends.memcached.PyMemcacheCache",
        "LOCATION": "memcached-1:11211",
        "KEY_PREFIX": "pymemcache:",
    },
    "pylibmc": {
        "BACKEND": "django.core.cache.backends.memcached.PyLibMCCache",
        "LOCATION": "memcached-2:11211",
        "KEY_PREFIX": "pylibmc:",
    },
    "redis-py": {
        "BACKEND": "django.core.cache.backends.redis.RedisCache",
        "LOCATION": "redis://redis:6379",
        "KEY_PREFIX": "redis:",
    },
}

DATABASES = _build_databases_setting()

PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]

SECRET_KEY = "django_tests_secret_key"  # noqa: S105

USE_TZ = False

if os.environ.get("XUNIT", "0").lower() in {"1", "on", "true", "yes"}:
    TEST_RUNNER = "xmlrunner.extra.djangotestrunner.XMLTestRunner"
    TEST_OUTPUT_DIR = "/django/output/xunit"
