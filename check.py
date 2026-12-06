#!/usr/bin/env python3
import subprocess
import urllib.request
import urllib.error
import sys

URL = "http://127.0.0.1"
TIMEOUT_SECONDS = 5

def check_nginx_service():
    try:
        result = subprocess.run(
            ["systemctl", "is-active", "nginx"],
            capture_output=True,
            text=True,
            timeout=TIMEOUT_SECONDS
        )
        status = result.stdout.strip()
        if result.returncode == 0 and status == "active":
            print(f"[PASS] Nginx service is active.")
            return True
        else:
            print(f"[FAIL] Nginx service status: {status or 'inactive/error'}")
            return False
    except subprocess.TimeoutExpired:
        print(f"[FAIL] systemctl check timed out after {TIMEOUT_SECONDS}s.")
        return False
    except Exception as e:
        print(f"[FAIL] systemctl check error: {e}")
        return False

def check_http_endpoint():
    try:
        with urllib.request.urlopen(URL, timeout=TIMEOUT_SECONDS) as response:
            code = response.getcode()
            if code == 200:
                print(f"[PASS] HTTP check succeeded ({URL} returned HTTP {code}).")
                return True
            else:
                print(f"[FAIL] HTTP check returned unexpected status: {code}")
                return False
    except urllib.error.URLError as e:
        print(f"[FAIL] HTTP connection failed: {e.reason}")
        return False
    except TimeoutError:
        print(f"[FAIL] HTTP request timed out after {TIMEOUT_SECONDS}s.")
        return False
    except Exception as e:
        print(f"[FAIL] HTTP check error: {e}")
        return False

if __name__ == "__main__":
    service_ok = check_nginx_service()
    http_ok = check_http_endpoint()

    if service_ok and http_ok:
        print("OVERALL STATUS: HEALTHY (Exit Code 0)")
        sys.exit(0)
    else:
        print("OVERALL STATUS: UNHEALTHY (Exit Code 1)")
        sys.exit(1)
