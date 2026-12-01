from datetime import datetime, timezone

from src.analytics.regional_events import RegionalEvent
from src.ui import presentation


def test_environment_event_without_mmsi_renders_as_env(monkeypatch):
    rendered = []
    monkeypatch.setattr(
        presentation.st, "markdown",
        lambda *args, **kwargs: None
    )
    monkeypatch.setattr(
        presentation.st, "code",
        lambda body, **kwargs: rendered.append(body)
    )

    event = RegionalEvent(
        event_type="ENVIRONMENT_CONTEXT_AVAILABLE",
        mmsi=None,
        timestamp=datetime(2026, 12, 1, tzinfo=timezone.utc),
        region_index=0,
        region_label="Miami",
    )

    presentation.render_regional_events([event])

    assert len(rendered) == 1
    assert "ENV · ENVIRONMENT_CONTEXT_AVAILABLE · Miami" in rendered[0]
    assert "None" not in rendered[0]


def test_vessel_event_preserves_real_mmsi(monkeypatch):
    rendered = []
    monkeypatch.setattr(
        presentation.st, "markdown",
        lambda *args, **kwargs: None
    )
    monkeypatch.setattr(
        presentation.st, "code",
        lambda body, **kwargs: rendered.append(body)
    )

    event = RegionalEvent(
        event_type="VESSEL_ENTERED_REGION",
        mmsi="123456789",
        timestamp=datetime(2026, 12, 1, tzinfo=timezone.utc),
        region_index=0,
        region_label="Miami",
    )

    presentation.render_regional_events([event])

    assert "123456789 · VESSEL_ENTERED_REGION · Miami" in rendered[0]
