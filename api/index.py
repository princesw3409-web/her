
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
        status, content_type, body = 200, b"text/html; charset=utf-8", html_bytes
        cache = b"no-cache"
    elif path == "/photo.jpg":
        status, content_type, body = 200, photo_mime.encode(), photo_bytes
        cache = b"max-age=3600"
    elif path == "/favicon.svg":
        status, content_type, body = 200, b"image/svg+xml", favicon_bytes
        cache = b"max-age=86400"
    else:
        status, content_type, body = 404, b"text/plain; charset=utf-8", b"Not found"
        cache = b"no-cache"

    await send({
        "type": "http.response.start",
        "status": status,
        "headers": [
            (b"content-type", content_type),
            (b"content-length", str(len(body)).encode()),
            (b"cache-control", cache),
        ],
    })

    await send({
        "type": "http.response.body",
        "body": b"" if method == "HEAD" else body,
    })
