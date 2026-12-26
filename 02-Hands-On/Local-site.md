[Hands-On](./) · [Ports refresher](../01-Foundation/03-Packets-and-ports.md)

# Run a website on your own computer

**Prediction** · If you turn off Wi-Fi, can a browser still open a website running on the same laptop?

```mermaid
flowchart TD
 B["Browser on my laptop"] -->|"HTTP to 127.0.0.1 port 8765"| S["Python on the same laptop"]
 S -->|"GET /"| F["Read index.html"]
 S -->|"GET /missing"| N["No such file"]
 F --> A["200 OK"]
 N --> D["404 Not Found"]
```

**127.0.0.1** is a loopback address. It leads back to this device. The request stays inside the computer. You can do the exercise offline. On your phone, that same address points to the phone.

## Start the server

Open a terminal. Run `py -3` on Windows or `python3` on macOS or Linux. At the Python prompt, paste the following block. Press Enter on an empty line to start it. If Python is unavailable, use the example log below.

```python
import http.server
import pathlib
import tempfile
from functools import partial

with tempfile.TemporaryDirectory() as folder:
    page = pathlib.Path(folder, "index.html")
    page.write_text("<h1>Hyper-Net</h1>", encoding="utf-8")
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=folder)
    with http.server.HTTPServer(("127.0.0.1", 8765), handler) as server:
        print("Open http://127.0.0.1:8765/ and press Ctrl+C here to stop")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped")
```

The server exposes only a new temporary folder on loopback. It removes that folder when stopped normally. If the port is in use, change 8765 in the code and addresses to 8766. This is a [local teaching server](https://docs.python.org/3/library/http.server.html).

## Change one thing at a time

| Try | Browser address | Look for |
| --- | --- | --- |
| 1 | `http://127.0.0.1:8765/` | Hyper-Net heading |
| 2 | `http://127.0.0.1:8765/missing` | Error page from Python |
| 3 | Stop with Ctrl+C in the terminal, then open `http://127.0.0.1:8765/new` | Browser connection error |

Use plain HTTP here. The server has no TLS setup. The fresh path in trial 3 avoids reusing an old page. Type `exit()` to leave Python.

## Read the evidence

```text
"GET / HTTP/1.1" 200 -
"GET /missing HTTP/1.1" 404 -
```

An extra request for `/favicon.ico` can come from the browser looking for a tab icon.

<details>
<summary>Why is there no third line after stopping?</summary>

A 404 is an answer from a working HTTP server. After shutdown there is no listener to accept the connection or write a log. The browser may report a refused connection. Neither experiment needed a DNS lookup because you typed an IP address.

</details>

[Next · Give a site a name on paper →](Domains.md)
