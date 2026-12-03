from pathlib import Path

from omnix_cli.cli.commands import decisions, tasks
from omnix_cli.core.local_records import LocalRecords
from omnix_cli.core.state_manager import StateManager


def test_local_decision_and_task_publish_are_explicit_and_remember_remote_ids(
    tmp_path: Path, monkeypatch
) -> None:
    state = StateManager(tmp_path)
    state.init_project(project_name="Example")
    records = LocalRecords(state)
    decision = records.add("decisions", "Adopt SQLite", "For local persistence")
    task = records.add("tasks", "Ship integration")

    class FakeApi:
        def __init__(self) -> None:
            self.requests: list[tuple[str, str, dict | None]] = []

        def request(self, method: str, path: str, payload: dict | None = None) -> dict:
            self.requests.append((method, path, payload))
            return {"id": "web-" + path.rsplit("/", 1)[-1]}

        def close(self) -> None:
            pass

    decision_api = FakeApi()
    task_api = FakeApi()
    monkeypatch.setattr(decisions, "_api", lambda _workspace: decision_api)
    monkeypatch.setattr(tasks, "_api", lambda _workspace: task_api)

    decisions.decisions_command("publish", decision["id"], workspace=tmp_path)
    tasks.tasks_command("publish", task["id"], workspace=tmp_path)

    saved = records.read()
    assert saved["decisions"][0]["web_id"] == "web-decisions"
    assert saved["tasks"][0]["web_id"] == "web-tasks"
    assert decision_api.requests[0][2]["client_nonce"] == decision["id"]
    assert task_api.requests[0][2]["client_nonce"] == task["id"]
