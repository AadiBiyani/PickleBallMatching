"""Exercise the actual worker-to-harness path with fabricated detections."""

import json

import pytest
import worker

cv2 = pytest.importorskip("cv2")
np = pytest.importorskip("numpy")


@pytest.fixture
def worker_request(tmp_path):
    video = tmp_path / "fixture.avi"
    writer = cv2.VideoWriter(str(video), cv2.VideoWriter_fourcc(*"MJPG"), 10, (200, 440))
    assert writer.isOpened()
    for _ in range(4):
        writer.write(np.zeros((440, 200, 3), dtype=np.uint8))
    writer.release()
    return {
        "operation": "analyze",
        "kind": "mediapipe",
        "video": str(video),
        "analysis": {
            "start_frame": 1,
            "max_frames": 3,
            "sample_fps": 10,
            "selections": [],
            "calibration": {
                "width": 200,
                "height": 440,
                "corners_px": [[0, 0], [200, 0], [200, 440], [0, 440]],
            },
        },
    }


def test_worker_uses_shared_geometry_and_retains_missing_samples(worker_request, tmp_path, monkeypatch):
    from harness.analyzers import base
    from harness.contract import LocatedPoint

    class Analyzer:
        kind, model_id = "mediapipe", "fabricated-test-points"
        closed = False

        def locate(self, frames):
            return [
                LocatedPoint(frame.index, None, None)
                if frame.source_frame_index == 2
                else LocatedPoint(frame.index, 50, 250)
                for frame in frames
            ]

        def close(self):
            self.closed = True

    analyzer = Analyzer()
    monkeypatch.setattr(base, "create_analyzer", lambda *a, **kw: analyzer)
    monkeypatch.setattr(worker.importlib.metadata, "version", lambda _: "fixture")
    result = worker.analyze(worker_request, tmp_path)
    assert analyzer.closed
    assert [r["source_frame_index"] for r in result["rows"]] == [1, 2, 3]
    assert [r["time_s"] for r in result["rows"]] == [0.1, 0.2, 0.3]
    assert result["rows"][0]["x_ft"] == pytest.approx(5)
    assert result["rows"][0]["y_ft"] == pytest.approx(25)
    assert result["rows"][0]["zone"] == "kitchen_left"
    assert result["rows"][1]["zone"] == "not_visible" and result["rows"][1]["x_ft"] is None
    assert result["summary"]["missing_frames"] == 1
    provenance = json.loads((tmp_path / "provenance.json").read_text())
    assert not provenance["accuracy_evaluated"] and provenance["attempts_source"] == "unavailable"
    assert provenance["analysis"]["calibration"] == worker_request["analysis"]["calibration"]


def test_worker_refuses_dimensions_for_another_clip(worker_request):
    worker_request["analysis"]["calibration"]["width"] = 300
    with pytest.raises(ValueError, match="dimensions"):
        worker.validate(worker_request, {"width": 200, "height": 440, "frame_count": 4})


@pytest.mark.parametrize("target,prompt", [("near_player", "foot_gemini_v1"), ("right_pair", "foot_gemini_v1_right")])
def test_gemini_session_uses_prompt_and_shared_projection(worker_request, tmp_path, monkeypatch, target, prompt):
    from fastapi.testclient import TestClient
    from harness.analyzers.gemini import GeminiAnalyzer
    from harness.cache import ResponseCache

    from app import clips, tracking
    from app.main import app
    from app.schemas import Clip
    from app.vision import workers

    video = worker.Path(worker_request["video"])
    monkeypatch.setattr(clips, "resolve", lambda _: (Clip(id="fixture", name="fixture"), video))
    monkeypatch.setattr(workers, "interpreter", lambda _: video)
    monkeypatch.setattr(tracking, "RUNTIME", tmp_path)
    monkeypatch.setattr(worker.importlib.metadata, "version", lambda _: "fixture")
    monkeypatch.setattr(ResponseCache, "__init__", lambda self, root: setattr(self, "root", tmp_path / "cache"))
    calls = []

    def reply(analyzer, frames, jpegs):
        calls.append(analyzer.prompt_version)
        return json.dumps({"frames": [
            {"frame_index": 0, "foot_x": 250, "foot_y": 750},
            {"frame_index": 1, "foot_x": None, "foot_y": None},
            # Missing third response should survive in track.json as invalid_response.
        ]})

    def invoke(kind, request, directory):
        directory.mkdir(parents=True)
        return worker.analyze(request, directory)

    monkeypatch.setattr(GeminiAnalyzer, "_send", reply)
    monkeypatch.setattr(tracking, "invoke", invoke)
    client = TestClient(app)
    sid = client.post("/api/sessions", json={
        "drill_id": "lateral-prescribed", "drill_version": "1.0", "feed_method": "human_feeder",
        "capture_started_at": "2026-12-06T10:00:00Z", "capture_ended_at": "2026-12-06T10:00:01Z",
    }).json()["id"]
    path = f"/api/sessions/{sid}"
    options = dict(worker_request["analysis"], gemini_target=target)
    body = {"model_id": "gemini:gemini-3.8-flash", "clip_id": "fixture", "analysis": options}
    assert client.post(path + "/upload", json=body).status_code == 400
    assert client.post(path + "/upload", json=dict(body, consent_confirmed="true")).status_code == 422
    assert calls == []
    assert client.post(path + "/upload", json=dict(body, consent_confirmed=True)).is_success
    assert client.get(path).json()["status"] == "completed"
    assert calls == [prompt]
    rows = client.get(path + "/track").json()
    assert [r["source_frame_index"] for r in rows] == [1, 2, 3]
    assert [r["status"] for r in rows] == ["ok", "not_visible", "invalid_response"]
    assert rows[0]["player_id"] == target and rows[0]["x_ft"] == pytest.approx(5)
    assert rows[0]["y_ft"] == pytest.approx(33) and rows[0]["zone"] == "transition_left"
    assert rows[2]["reason"] == "missing_frame" and rows[2]["x_ft"] is None
    assert client.get(path + "/artifacts/track.json").json() == rows
    audit = client.get(path + "/artifacts/provenance.json").json()
    assert audit["consent_confirmed"] and audit["players"][target]["analyzer"]["prompt_version"] == prompt
    assert client.get(path + "/results").json()["attempts_source"] == "unavailable"
