"""Launch the web application: ``python -m app``.

Serves the API and (if built) the frontend at http://127.0.0.1:8000 and opens
a browser. Build the frontend first with ``cd frontend && npm run build``.
"""

from __future__ import annotations

import os
import threading
import webbrowser

HOST = "127.0.0.1"
PORT = 8000
URL = f"http://{HOST}:{PORT}"


def _open_browser() -> None:
    if os.environ.get("HARRY_NO_BROWSER"):
        return
    threading.Timer(1.0, lambda: webbrowser.open(URL)).start()


def main() -> None:
    import uvicorn

    print(f"Harry AI OS web app running at {URL}")
    _open_browser()
    uvicorn.run("app.server:app", host=HOST, port=PORT, log_level="info")


if __name__ == "__main__":
    main()
