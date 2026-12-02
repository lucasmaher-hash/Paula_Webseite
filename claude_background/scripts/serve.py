"""Local dev server, laid out like the live site and without browser caching.
Start from the repo root: python3 claude_background/scripts/serve.py  (port 8080, also reachable in the LAN)
  / -> Paula's website; /v2/ -> Ammers course version. /v1/ redirects to the official site.
  /index-experimentell.html and /1/ redirect like on the live site."""
import http.server, pathlib, posixpath, urllib.parse
repo = pathlib.Path(__file__).resolve().parents[2]
# V1 is an asset compatibility namespace only; every old HTML entry redirects below.
SITES = {'/v2/': repo / 'Ammers website v2', '/v1/': repo / 'Ammers website v1'}
PAULA = repo / "Paula's website"
REDIRECTS = {'/index-experimentell.html': '/', '/font-gambarino.html': '/', '/font-melodrama.html': '/', '/v2/font-gambarino.html': '/v2/', '/v2/font-melodrama.html': '/v2/', '/1': '/v2/', '/1/': '/v2/', '/1/index.html': '/v2/', '/v1': '/', '/v2': '/v2/'}
class Handler(http.server.SimpleHTTPRequestHandler):
    def redirect_if_needed(self):
        path = urllib.parse.urlsplit(self.path)
        target = REDIRECTS.get(path.path)
        if path.path.startswith('/v1/'):
            rest = path.path[len('/v1/'):]
            if rest == '' or rest.endswith('.html'):
                target = '/' if rest in ('', 'index.html', 'font-gambarino.html', 'font-melodrama.html') else '/' + rest
        if target is None:
            return False
        self.send_response(302)
        self.send_header('Location', target + (('?' + path.query) if path.query else ''))
        self.end_headers()
        return True
    def do_GET(self):
        if not self.redirect_if_needed():
            super().do_GET()
    def do_HEAD(self):
        if not self.redirect_if_needed():
            super().do_HEAD()
    def translate_path(self, path):
        p = urllib.parse.unquote(urllib.parse.urlsplit(path).path)
        base, rest = PAULA, p
        for prefix, folder in SITES.items():
            if p.startswith(prefix): base, rest = folder, p[len(prefix) - 1:]
        parts = [s for s in posixpath.normpath(rest).split('/') if s and s not in ('.', '..')]
        return str(base.joinpath(*parts)) + ('/' if rest.endswith('/') else '')
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, must-revalidate'); self.send_header('Pragma', 'no-cache'); self.send_header('Expires', '0')
        super().end_headers()
http.server.ThreadingHTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
