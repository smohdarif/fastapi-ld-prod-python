import logging, time
from typing import Optional
from ldclient import LDClient, Config
from ldclient.config import HTTPConfig
from .config import settings

log = logging.getLogger("app.ld")
_client: Optional[LDClient] = None

def init_client() -> LDClient:
    global _client
    if _client:
        return _client

    http_config = None
    if settings.LD_RELAY_PROXY_BASE_URI:
        http_config = HTTPConfig(
            base_uri=str(settings.LD_RELAY_PROXY_BASE_URI),
            stream_uri=str(settings.LD_RELAY_PROXY_BASE_URI),
            events_uri=str(settings.LD_RELAY_PROXY_BASE_URI),
        )

    cfg = Config(
        sdk_key=settings.LD_SDK_KEY,
        streaming=settings.LD_STREAMING,
        send_events=settings.LD_EVENTS,
        http=http_config,
    )

    _client = LDClient(cfg)
    # Allow initial bootstrap
    time.sleep(settings.LD_STARTUP_INIT_WAIT_SECS)
    log.info("LaunchDarkly client initialized (initialized=%s)", _client.is_initialized())
    return _client

def get_client() -> LDClient:
    return _client or init_client()

def close_client() -> None:
    global _client
    if _client:
        try:
            _client.flush()
            _client.close()
            log.info("LaunchDarkly client closed")
        finally:
            _client = None
