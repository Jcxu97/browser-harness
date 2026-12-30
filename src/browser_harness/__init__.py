"""Browser Harness core package."""
import os

# The daemon prefixes the title of its tab with a horse emoji. In this fork the
# daemon starts on a tab of the user's own window, so keep the marker off unless
# someone asks for it. Set here so that the daemon process gets it too.
os.environ.setdefault("BH_TAB_MARKER", "0")

# Windows hosts launched before the daily Chrome setting was saved may not
# inherit it. Only use the configured daily endpoint, never probe other profiles.
def _daily_defaults(env):
    if env.get("BU_CDP_WS") or env.get("BH_SAFE_MODE") == "0":
        return
    daily = "http://127.0.0.1:9222"
    if env.setdefault("BU_CDP_URL", daily) == daily and not env.get("BU_NAME"):
        # Keep the protocol-1 daemon available to processes already using it.
        env["BU_NAME"] = "daily"


if os.name == "nt" and not os.environ.get("BH_HOME"):
    _daily_defaults(os.environ)
