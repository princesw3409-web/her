@'
import app as site

photo_bytes, photo_mime = site.load_photo_bytes(None)
html_bytes = site.HTML_PAGE.encode("utf-8")
favicon_bytes = site.FAVICON_SVG.encode("utf-8")

async def app(scope, receive, send):
    if scope["type"] != "http":
        return

    path = scope.get("path", "/")
    method = scope.get("method", "GET")

    if path in ("/", "/index.html"):
        status = 200
        content_type = b"text/html; charset=utf-8"
        body = html_bytes
        cache = b"no-cache"

    elif path == "/photo.jpg":
        status = 200
        content_type = photo_mime.encode()
        body = photo_bytes
        cache = b"max-age=3600"

    elif path == "/favicon.svg":
        status = 200
        content_type = b"image/svg+xml"
        body = favicon_bytes
        cache = b"max-age=86400"

    else:
        status = 404
        content_type = b"text/plain; charset=utf-8"
        body = b"Not found"
        cache = b"no-cache"

    headers = [
        (b"content-type", content_type),
        (b"content-length", str(len(body)).encode()),
        (b"cache-control", cache),
    ]

    await send({
        "type": "http.response.start",
        "status": status,
        "headers": headers,
    })

    await send({
        "type": "http.response.body",
        "body": b"" if method == "HEAD" else body,
    })
'@ | Set-Content -Encoding UTF8 api/index.py
