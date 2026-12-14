"""Durability test for the SQLite store"""

import pytest

from app.store import BaselineRecord, SqliteStore, VerificationRecord

pytestmark = [pytest.mark.unit]


def test_baseline_survives_reopen(tmp_path):
    db_file = tmp_path / "ivs_test.db"

    # First instance: write a baseline, then drop the instance.
    store_a = SqliteStore(str(db_file))
    store_a.put_baseline(
        BaselineRecord(
            baseline_id="bl_restart",
            tenant_id="tenant_a",
            kind="file",
            sha256="a" * 64,
            algorithm="sha256",
            registered_at="2026-12-14T10:00:00Z",
        )
    )
    del store_a

    # Second instance on the SAME file: data must still be there.
    store_b = SqliteStore(str(db_file))
    found = store_b.get_baseline("bl_restart")

    assert found is not None
    assert found.baseline_id == "bl_restart"
    assert found.sha256 == "a" * 64


def test_verification_survives_reopen(tmp_path):
    db_file = tmp_path / "ivs_test.db"

    store_a = SqliteStore(str(db_file))
    store_a.put_verification(
        VerificationRecord(
            verification_id="vr_restart",
            baseline_id="bl_restart",
            tenant_id="tenant_a",
            verdict="intact",
            detail={"hash_match": True},
            checked_at="2026-12-14T11:00:00Z",
        )
    )
    del store_a

    store_b = SqliteStore(str(db_file))
    found = store_b.get_verification("vr_restart")

    assert found is not None
    assert found.verdict == "intact"
    assert found.detail["hash_match"] is True
