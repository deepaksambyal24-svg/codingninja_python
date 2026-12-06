"""
Acme Operations - Automated Website Uptime Monitor & WhatsApp Group Alerter
-------------------------------------------------------------------
Replaces manual human website checks across all 16 organization websites.
Checks all enabled sites concurrently, debounces transient blips (2 consecutive
failures required), and sends formatted alerts directly to your WhatsApp group.
"""

import json
import logging
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
SITES_FILE = BASE_DIR / "sites.json"
STATE_FILE = BASE_DIR / "monitor_state.json"
LOG_FILE = BASE_DIR / "monitor.log"

ORG_NAME = os.getenv("ORG_NAME", "Acme Operations")
CHECK_INTERVAL_SECONDS = int(os.getenv("CHECK_INTERVAL_SECONDS", "60"))
FAILURE_THRESHOLD = int(os.getenv("FAILURE_THRESHOLD", "2"))
NOTIFY_ON_RECOVERY = os.getenv("NOTIFY_ON_RECOVERY", "true").lower() == "true"

WHATSAPP_PROVIDER = os.getenv("WHATSAPP_PROVIDER", "green_api")
WHATSAPP_GROUP_NAME = os.getenv("WHATSAPP_GROUP_NAME", "Website Incident Alerts")
WHATSAPP_GROUP_ID = os.getenv("WHATSAPP_GROUP_ID", "120363029182736455@g.us")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger("pulsewatch")


def load_sites() -> List[Dict[str, Any]]:
    with open(SITES_FILE, "r", encoding="utf-8") as f:
        sites = json.load(f)
    return [s for s in sites if s.get("enabled", True)]


def load_state() -> Dict[str, Dict[str, Any]]:
    if not STATE_FILE.exists():
        return {}
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_state(state: Dict[str, Dict[str, Any]]) -> None:
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def check_single_site(site: Dict[str, Any]) -> Tuple[str, bool, Optional[int], int, str]:
    """Check one website and return (site_id, is_up, http_code, latency_ms, error_msg)."""
    site_id = site["id"]
    url = site["url"]
    expected_status = int(site.get("expected_status", 200))
    expected_keyword = site.get("expected_keyword", "").strip()
    timeout = int(site.get("timeout_seconds", 10))

    headers = {
        "User-Agent": "PulseWatch-UptimeMonitor/1.0",
        "Cache-Control": "no-cache",
    }

    start = time.perf_counter()
    try:
        resp = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True)
        latency_ms = int((time.perf_counter() - start) * 1000)

        if resp.status_code != expected_status:
            return (
                site_id,
                False,
                resp.status_code,
                latency_ms,
                f"Expected HTTP {expected_status}, got HTTP {resp.status_code}",
            )

        if expected_keyword and expected_keyword not in resp.text:
            return (
                site_id,
                False,
                resp.status_code,
                latency_ms,
                f"Missing expected page keyword: '{expected_keyword}'",
            )

        return (site_id, True, resp.status_code, latency_ms, "")
    except requests.exceptions.Timeout:
        latency_ms = int((time.perf_counter() - start) * 1000)
        return (site_id, False, None, latency_ms, f"Request timed out after {timeout}s")
    except requests.exceptions.SSLError as exc:
        latency_ms = int((time.perf_counter() - start) * 1000)
        return (site_id, False, None, latency_ms, f"SSL certificate error: {exc}")
    except requests.exceptions.RequestException as exc:
        latency_ms = int((time.perf_counter() - start) * 1000)
        return (site_id, False, None, latency_ms, f"Connection failed: {exc}")


def format_down_message(
    site: Dict[str, Any],
    http_code: Optional[int],
    latency_ms: int,
    error_msg: str,
    failures: int,
) -> str:
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    status_line = f"HTTP {http_code}" if http_code is not None else "No Response / Connection Error"
    return (
        f"🚨 *WEBSITE DOWN ALERT — {ORG_NAME}*\n\n"
        f"*Website:* {site['name']}\n"
        f"*URL:* {site['url']}\n"
        f"*Status:* {status_line}\n"
        f"*Error:* {error_msg}\n"
        f"*Failed Checks:* {failures} consecutive ({latency_ms} ms)\n"
        f"*Concerned Team:* {site['concerned_team']} ({site.get('team_contact', 'On-Call')})\n"
        f"*Detected At:* {now_str}\n\n"
        f"Please investigate immediately and reply in *{WHATSAPP_GROUP_NAME}* once acknowledged."
    )


def format_recovery_message(site: Dict[str, Any], http_code: Optional[int], latency_ms: int) -> str:
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    return (
        f"✅ *WEBSITE RECOVERED — {ORG_NAME}*\n\n"
        f"*Website:* {site['name']}\n"
        f"*URL:* {site['url']}\n"
        f"*Status:* HTTP {http_code} ({latency_ms} ms)\n"
        f"*Concerned Team:* {site['concerned_team']}\n"
        f"*Recovered At:* {now_str}"
    )


def send_whatsapp_group_message(message: str, site: Dict[str, Any], event_type: str) -> bool:
    """Dispatch alert message to WhatsApp group via configured provider."""
    provider = WHATSAPP_PROVIDER.lower().strip()

    try:
        if provider == "green_api":
            base_url = os.getenv("GREEN_API_URL", "https://api.green-api.com").rstrip("/")
            instance_id = os.environ["GREEN_API_INSTANCE_ID"]
            token = os.environ["GREEN_API_TOKEN"]
            endpoint = f"{base_url}/waInstance{instance_id}/sendMessage/{token}"
            payload = {"chatId": WHATSAPP_GROUP_ID, "message": message}
            r = requests.post(endpoint, json=payload, timeout=15)
            r.raise_for_status()
            logger.info("WhatsApp group alert sent via Green-API: %s", r.text)
            return True

        elif provider == "whapi":
            token = os.environ["WHAPI_TOKEN"]
            endpoint = "https://gate.whapi.cloud/messages/text"
            headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
            payload = {"to": WHATSAPP_GROUP_ID, "body": message}
            r = requests.post(endpoint, headers=headers, json=payload, timeout=15)
            r.raise_for_status()
            logger.info("WhatsApp group alert sent via Whapi.Cloud: %s", r.text)
            return True

        elif provider == "twilio":
            sid = os.environ["TWILIO_ACCOUNT_SID"]
            token = os.environ["TWILIO_AUTH_TOKEN"]
            from_num = os.environ["TWILIO_FROM_WHATSAPP"]
            to_num = os.environ["TWILIO_TO_WHATSAPP"]
            endpoint = f"https://api.twilio.com/2010-04-01/Accounts/{sid}/Messages.json"
            r = requests.post(
                endpoint,
                auth=(sid, token),
                data={"From": from_num, "To": to_num, "Body": message},
                timeout=15,
            )
            r.raise_for_status()
            logger.info("WhatsApp alert sent via Twilio.")
            return True

        elif provider == "meta_cloud":
            phone_id = os.environ["META_PHONE_NUMBER_ID"]
            token = os.environ["META_ACCESS_TOKEN"]
            to_num = os.environ["META_TO_NUMBER"]
            endpoint = f"https://graph.facebook.com/v20.0/{phone_id}/messages"
            headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
            payload = {
                "messaging_product": "whatsapp",
                "to": to_num,
                "type": "text",
                "text": {"body": message},
            }
            r = requests.post(endpoint, headers=headers, json=payload, timeout=15)
            r.raise_for_status()
            logger.info("WhatsApp alert sent via Meta Cloud API.")
            return True

        elif provider == "webhook":
            webhook_url = os.environ["ALERT_WEBHOOK_URL"]
            payload = {
                "event": event_type,
                "organization": ORG_NAME,
                "group_name": WHATSAPP_GROUP_NAME,
                "group_id": WHATSAPP_GROUP_ID,
                "site": site,
                "message": message,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
            r = requests.post(webhook_url, json=payload, timeout=15)
            r.raise_for_status()
            logger.info("Alert delivered to Webhook (%s).", r.status_code)
            return True

        elif provider == "pywhatkit":
            # Requires a desktop session with WhatsApp Web logged into default browser
            import pywhatkit  # type: ignore

            group_invite_code = WHATSAPP_GROUP_ID.split("/")[-1]
            pywhatkit.sendwhatmsg_to_group_instantly(
                group_id=group_invite_code,
                message=message,
                wait_time=15,
                tab_close=True,
            )
            logger.info("WhatsApp group alert sent via PyWhatKit.")
            return True

        else:
            logger.warning("Unknown WHATSAPP_PROVIDER '%s'. Printing message only:\n%s", provider, message)
            return False

    except Exception as exc:
        logger.error("Failed to send WhatsApp message via %s: %s", provider, exc)
        return False


def run_check_cycle() -> None:
    sites = load_sites()
    state = load_state()
    site_map = {s["id"]: s for s in sites}

    logger.info("Checking %d websites...", len(sites))

    with ThreadPoolExecutor(max_workers=min(12, max(1, len(sites)))) as pool:
        futures = [pool.submit(check_single_site, site) for site in sites]
        for future in as_completed(futures):
            site_id, is_up, http_code, latency_ms, error_msg = future.result()
            site = site_map[site_id]
            entry = state.get(site_id, {"consecutive_failures": 0, "alert_active": False})

            if is_up:
                logger.info("[UP]   %-28s HTTP %s (%d ms)", site["name"], http_code, latency_ms)
                if entry.get("alert_active") and NOTIFY_ON_RECOVERY:
                    recovery_msg = format_recovery_message(site, http_code, latency_ms)
                    send_whatsapp_group_message(recovery_msg, site, "recovery")
                entry["consecutive_failures"] = 0
                entry["alert_active"] = False
            else:
                entry["consecutive_failures"] = int(entry.get("consecutive_failures", 0)) + 1
                logger.warning(
                    "[DOWN] %-28s %s (failure %d/%d)",
                    site["name"],
                    error_msg,
                    entry["consecutive_failures"],
                    FAILURE_THRESHOLD,
                )
                if entry["consecutive_failures"] >= FAILURE_THRESHOLD and not entry.get("alert_active"):
                    down_msg = format_down_message(
                        site, http_code, latency_ms, error_msg, entry["consecutive_failures"]
                    )
                    send_whatsapp_group_message(down_msg, site, "down")
                    entry["alert_active"] = True

            entry["last_checked_at"] = datetime.now(timezone.utc).isoformat()
            entry["last_http_code"] = http_code
            entry["last_latency_ms"] = latency_ms
            state[site_id] = entry

    save_state(state)


def main() -> None:
    once_mode = "--once" in sys.argv
    logger.info(
        "Started %s Website Monitor (interval=%ss, threshold=%d, provider=%s)",
        ORG_NAME,
        CHECK_INTERVAL_SECONDS,
        FAILURE_THRESHOLD,
        WHATSAPP_PROVIDER,
    )

    if once_mode:
        run_check_cycle()
        return

    while True:
        try:
            run_check_cycle()
        except Exception as exc:
            logger.exception("Unexpected error during check cycle: %s", exc)
        time.sleep(CHECK_INTERVAL_SECONDS)


if __name__ == "__main__":
    main()
