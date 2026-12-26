import sys
import time
import urllib.request
import urllib.error

URL = "http://192.168.74.130"
TIMEOUT = 5

def main():
    start = time.time()
    try:
        with urllib.request.urlopen(URL, timeout=TIMEOUT) as resp:
            elapsed = (time.time() - start) * 1000
            status = resp.status
            if status == 200:
                print(f"[OK] {URL} | HTTP {status} | {elapsed:.1f} ms")
                sys.exit(0)
            else:
                print(f"[FAIL] {URL} | HTTP {status} | {elapsed:.1f} ms")
                sys.exit(1)
    except urllib.error.HTTPError as e:
        elapsed = (time.time() - start) * 1000
        print(f"[FAIL] {URL} | HTTP {e.code} ({e.reason}) | {elapsed:.1f} ms")
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"[FAIL] {URL} | Connection Error: {e.reason}")
        sys.exit(1)
    except Exception as e:
        print(f"[FAIL] {URL} | Unexpected Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
