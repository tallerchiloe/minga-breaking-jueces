#!/usr/bin/env python3
"""
La Minga Breaking - servidor local de jueces (funciona sin internet).

Uso:  python server.py            (o doble clic en "Iniciar Windows.bat" / "Iniciar Mac.command")
      python server.py --puerto 9000
      python server.py --borrar   (empieza un evento nuevo, borra batallas, votos y fotos)

Solo usa la libreria estandar de Python 3.8+. No necesita instalar nada.
"""
import json, os, random, re, socket, subprocess, sys, threading, time, webbrowser, argparse
from urllib.parse import unquote
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

# PINs: dejalos vacios para que se generen solos (quedan guardados en data.json).
# Si quieres uno fijo, escribelo aqui, por ejemplo ADMIN_PIN = "2026".
ADMIN_PIN = ""
JUEZ_PIN = ""

BASE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(BASE, "public")
DATA = os.path.join(BASE, "data.json")
MAX_BODY = 12 * 1024 * 1024
MEDIA = os.path.join(BASE, "media")
MAX_MEDIA = 2 * 1024 * 1024 * 1024
MEDIA_KINDS = {".jpg": "image", ".jpeg": "image", ".png": "image", ".gif": "image", ".webp": "image",
               ".mp4": "video", ".webm": "video", ".mov": "video", ".m4v": "video", ".pdf": "pdf",
               ".mp3": "audio", ".wav": "audio", ".m4a": "audio", ".ogg": "audio"}
TYPES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp",
         ".mp4": "video/mp4", ".webm": "video/webm", ".mov": "video/quicktime", ".m4v": "video/mp4", ".pdf": "application/pdf",
         ".mp3": "audio/mpeg", ".wav": "audio/wav", ".m4a": "audio/mp4", ".ogg": "audio/ogg",
         ".html": "text/html; charset=utf-8", ".png": "image/png", ".ttf": "font/ttf",
         ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8",
         ".ico": "image/x-icon", ".txt": "text/plain; charset=utf-8"}

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

lock = threading.Condition()
state = {"v": 1, "pv": 1, "bv": 1, "mv": 1, "media": [], "ev": None, "votes": {}, "photos": {}, "pins": {}, "brand": {}}


def load(reset=False):
    if not reset and os.path.exists(DATA):
        try:
            with open(DATA, encoding="utf-8") as f:
                d = json.load(f)
            for k in ("ev", "votes", "photos", "pins", "shortcut", "brand", "media"):
                if k in d:
                    state[k] = d[k]
        except Exception as e:
            print("Aviso: no se pudo leer data.json (%s). Se parte de cero." % e)
    pins = state.get("pins") or {}
    if ADMIN_PIN:
        pins["admin"] = ADMIN_PIN
    if JUEZ_PIN:
        pins["juez"] = JUEZ_PIN
    pins.setdefault("admin", "%04d" % random.randint(0, 9999))
    pins.setdefault("juez", "%04d" % random.randint(0, 9999))
    if pins["juez"] == pins["admin"]:
        pins["juez"] = "%04d" % ((int(pins["admin"]) + 1) % 10000)
    state["pins"] = pins
    save()


def save():
    tmp = DATA + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({k: state.get(k) for k in ("ev", "votes", "photos", "pins", "shortcut", "brand", "media")}, f, ensure_ascii=False)
    os.replace(tmp, DATA)


def bump(photos=False, brand=False, media=False):
    state["v"] += 1
    if media:
        state["mv"] += 1
    if photos:
        state["pv"] += 1
    if brand:
        state["bv"] += 1
    save()
    lock.notify_all()


def local_ips():
    ips = set()
    for target in ("10.255.255.255", "192.168.255.255", "8.8.8.8"):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect((target, 1))
            ips.add(s.getsockname()[0])
            s.close()
        except Exception:
            pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ips.add(info[4][0])
    except Exception:
        pass
    return sorted(ip for ip in ips if not ip.startswith("127.") and not ip.startswith("169.254."))


class H(BaseHTTPRequestHandler):
    server_version = "MingaJueces/1.0"

    def log_message(self, *a):
        pass

    def is_local(self):
        return self.client_address[0] in ("127.0.0.1", "::1")

    def send_json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n <= 0 or n > MAX_BODY:
            return None
        try:
            return json.loads(self.rfile.read(n).decode("utf-8"))
        except Exception:
            return None

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/api/state":
            q = parse_qs(u.query)
            try:
                since = int(q.get("v", ["0"])[0])
            except ValueError:
                since = 0
            with lock:
                end = time.time() + 25
                while state["v"] <= since and time.time() < end:
                    lock.wait(end - time.time())
                out = {"v": state["v"], "pv": state["pv"], "bv": state["bv"], "mv": state["mv"], "ev": state["ev"], "votes": state["votes"], "now": int(time.time() * 1000)}
            return self.send_json(out)
        if u.path == "/api/photos":
            with lock:
                return self.send_json({"pv": state["pv"], "photos": state["photos"]})
        if u.path == "/api/brand":
            with lock:
                return self.send_json({"bv": state["bv"], "brand": state.get("brand") or {}})
        if u.path == "/api/media":
            with lock:
                return self.send_json({"mv": state["mv"], "media": state["media"]})
        if u.path.startswith("/media/"):
            return self.send_media(unquote(u.path[7:]))
        if u.path == "/api/info":
            out = {"ips": local_ips(), "port": self.server.server_address[1]}
            if self.is_local():
                out["local"] = True
                out["pins"] = state["pins"]
            return self.send_json(out)
        path = "/index.html" if u.path in ("", "/") else u.path
        full = os.path.normpath(os.path.join(PUBLIC, path.lstrip("/")))
        if not full.startswith(PUBLIC) or not os.path.isfile(full):
            self.send_response(404)
            self.end_headers()
            return
        with open(full, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", TYPES.get(os.path.splitext(full)[1].lower(), "application/octet-stream"))
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(data)

    def send_media(self, name):
        if not re.fullmatch(r"[A-Za-z0-9._-]{1,140}", name or ""):
            self.send_response(404); self.end_headers(); return
        full = os.path.join(MEDIA, name)
        if not os.path.isfile(full):
            self.send_response(404); self.end_headers(); return
        size = os.path.getsize(full)
        start, end = 0, size - 1
        rng = self.headers.get("Range")
        m = re.match(r"bytes=(\d*)-(\d*)", rng or "")
        if m and (m.group(1) or m.group(2)):
            if m.group(1):
                start = int(m.group(1)); end = int(m.group(2)) if m.group(2) else size - 1
            else:
                start = max(0, size - int(m.group(2)))
            end = min(end, size - 1)
            if start > end:
                self.send_response(416); self.send_header("Content-Range", "bytes */%d" % size); self.end_headers(); return
            self.send_response(206)
            self.send_header("Content-Range", "bytes %d-%d/%d" % (start, end, size))
        else:
            self.send_response(200)
        self.send_header("Content-Type", TYPES.get(os.path.splitext(full)[1].lower(), "application/octet-stream"))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(end - start + 1))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        try:
            with open(full, "rb") as f:
                f.seek(start)
                left = end - start + 1
                while left > 0:
                    chunk = f.read(min(1024 * 1024, left))
                    if not chunk:
                        break
                    self.wfile.write(chunk)
                    left -= len(chunk)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass

    def upload_media(self):
        if self.headers.get("X-Pin", "") != state["pins"]["admin"]:
            return self.send_json({"error": "PIN de organizador incorrecto"}, 403)
        n = int(self.headers.get("Content-Length") or 0)
        raw = unquote(self.headers.get("X-Name", "archivo"))
        base, ext = os.path.splitext(raw)
        ext = ext.lower()
        kind = MEDIA_KINDS.get(ext)
        if not kind:
            return self.send_json({"error": "Formato no compatible. Usa JPG, PNG, MP4, MP3 o PDF (PowerPoint: Archivo > Exportar > PDF)."}, 415)
        if n <= 0 or n > MAX_MEDIA:
            return self.send_json({"error": "Archivo vacío o demasiado grande (máximo 2 GB)."}, 413)
        os.makedirs(MEDIA, exist_ok=True)
        safe = re.sub(r"[^A-Za-z0-9_-]+", "-", base).strip("-")[:60] or "archivo"
        fid = "%s-%s%s" % (format(int(time.time() * 1000), "x"), safe, ext)
        tmp = os.path.join(MEDIA, fid + ".part")
        try:
            with open(tmp, "wb") as f:
                left = n
                while left > 0:
                    chunk = self.rfile.read(min(1024 * 1024, left))
                    if not chunk:
                        raise IOError("conexión cortada")
                    f.write(chunk); left -= len(chunk)
            os.replace(tmp, os.path.join(MEDIA, fid))
        except Exception as e:
            try: os.remove(tmp)
            except OSError: pass
            return self.send_json({"error": "No se pudo guardar el archivo (%s)" % e}, 500)
        item = {"id": fid, "name": raw[:120], "kind": kind, "size": n, "t": int(time.time() * 1000)}
        with lock:
            state["media"].append(item)
            bump(media=True)
        return self.send_json({"ok": True, "item": item})

    def do_POST(self):
        u = urlparse(self.path)
        if u.path == "/api/media-upload":
            return self.upload_media()
        d = self.body()
        if not isinstance(d, dict):
            return self.send_json({"error": "datos inválidos"}, 400)
        pin = str(d.get("pin", ""))
        pins = state["pins"]
        is_admin = pin == pins["admin"]
        is_juez = is_admin or pin == pins["juez"]

        if u.path == "/api/login":
            role = d.get("role")
            ok = is_admin if role == "admin" else is_juez
            return self.send_json({"ok": ok}, 200 if ok else 403)

        if u.path == "/api/ev":
            if not is_admin:
                return self.send_json({"error": "PIN de organizador incorrecto"}, 403)
            if not isinstance(d.get("ev"), dict):
                return self.send_json({"error": "datos inválidos"}, 400)
            with lock:
                state["ev"] = d["ev"]
                bump()
                return self.send_json({"ok": True, "v": state["v"]})

        if u.path == "/api/vote":
            if not is_juez:
                return self.send_json({"error": "PIN de juez incorrecto"}, 403)
            vid, vote = str(d.get("id", ""))[:64], d.get("vote")
            if not vid or not isinstance(vote, dict) or vote.get("pick") not in ("a", "b", "t"):
                return self.send_json({"error": "voto inválido"}, 400)
            clean = {"name": str(vote.get("name", ""))[:40], "key": str(vote.get("key", ""))[:80],
                     "pick": vote["pick"], "t": int(time.time() * 1000)}
            with lock:
                ev = state["ev"] or {}
                if ev.get("phase") != "vote" or clean["key"] != ev.get("key"):
                    return self.send_json({"error": "La votación no está abierta"}, 409)
                state["votes"][vid] = clean
                bump()
                return self.send_json({"ok": True})

        if u.path == "/api/photo":
            if not is_admin:
                return self.send_json({"error": "PIN de organizador incorrecto"}, 403)
            pid, obj = str(d.get("id", ""))[:80], d.get("obj")
            if not pid:
                return self.send_json({"error": "datos inválidos"}, 400)
            with lock:
                if obj is None:
                    state["photos"].pop(pid, None)
                elif isinstance(obj, dict):
                    state["photos"][pid] = {k: v for k, v in obj.items()
                                            if k in ("a", "b") and isinstance(v, str) and v.startswith("data:image/")}
                bump(photos=True)
                return self.send_json({"ok": True})

        if u.path == "/api/brand":
            if not is_admin:
                return self.send_json({"error": "PIN de organizador incorrecto"}, 403)
            b = d.get("brand")
            if not isinstance(b, dict):
                return self.send_json({"error": "datos inválidos"}, 400)
            clean = {}
            for k in ("bg", "ink", "red", "blue", "acc"):
                v = str(b.get(k, ""))
                if len(v) == 7 and v.startswith("#"):
                    clean[k] = v
            for k, n in (("na", 14), ("nb", 14), ("words", 200)):
                if isinstance(b.get(k), str):
                    clean[k] = b[k][:n]
            if b.get("trs") in ("fast", "normal", "slow", "vslow"):
                clean["trs"] = b["trs"]
            if b.get("tr") in ("grad", "none"):
                clean["tr"] = b["tr"]
            if b.get("bgs") in ("solid", "split", "diag", "grad"):
                clean["bgs"] = b["bgs"]
            try:
                clean["gop"] = max(0, min(60, float(b.get("gop", 20))))
            except (TypeError, ValueError):
                pass
            import re as _re
            tx, pos = b.get("tx"), b.get("pos")
            if isinstance(tx, dict):
                clean["tx"] = {k: v.strip()[:80] for k, v in list(tx.items())[:60]
                               if isinstance(k, str) and _re.fullmatch(r"[A-Za-z0-9]{1,20}", k) and isinstance(v, str) and v.strip()}
            if isinstance(pos, dict):
                cp = {}
                for k, v in list(pos.items())[:60]:
                    if isinstance(k, str) and _re.fullmatch(r"[A-Za-z0-9]{1,20}", k) and isinstance(v, dict):
                        try:
                            cp[k] = {"x": max(-100.0, min(100.0, float(v.get("x", 0)))), "y": max(-100.0, min(100.0, float(v.get("y", 0))))}
                        except (TypeError, ValueError):
                            pass
                clean["pos"] = cp
            net = b.get("net")
            if isinstance(net, dict):
                clean["net"] = {"ssid": str(net.get("ssid", ""))[:32], "pass": str(net.get("pass", ""))[:63]}
            sz = b.get("sz")
            if isinstance(sz, dict):
                cz = {}
                for k, v in list(sz.items())[:60]:
                    if isinstance(k, str) and _re.fullmatch(r"[A-Za-z0-9]{1,20}", k):
                        try:
                            cz[k] = max(0.3, min(4.0, float(v)))
                        except (TypeError, ValueError):
                            pass
                clean["sz"] = cz
            logo = b.get("logo")
            if isinstance(logo, str) and logo.startswith("data:image/"):
                clean["logo"] = logo
            with lock:
                state["brand"] = clean
                bump(brand=True)
                return self.send_json({"ok": True})

        if u.path == "/api/media-del":
            if not is_admin:
                return self.send_json({"error": "PIN de organizador incorrecto"}, 403)
            mid = str(d.get("id", ""))
            with lock:
                state["media"] = [m for m in state["media"] if m.get("id") != mid]
                bump(media=True)
            if re.fullmatch(r"[A-Za-z0-9._-]{1,140}", mid):
                try: os.remove(os.path.join(MEDIA, mid))
                except OSError: pass
            return self.send_json({"ok": True})

        if u.path == "/api/media-order":
            if not is_admin:
                return self.send_json({"error": "PIN de organizador incorrecto"}, 403)
            ids = d.get("ids")
            if isinstance(ids, list):
                with lock:
                    by = {m["id"]: m for m in state["media"]}
                    state["media"] = [by[i] for i in ids if i in by] + [m for m in state["media"] if m["id"] not in ids]
                    bump(media=True)
            return self.send_json({"ok": True})

        if u.path == "/api/shutdown":
            if not (is_admin and self.is_local()):
                return self.send_json({"error": "Solo desde el computador servidor"}, 403)
            self.send_json({"ok": True})
            threading.Thread(target=self.server.shutdown, daemon=True).start()
            return

        if u.path == "/api/clear-votes":
            if not is_admin:
                return self.send_json({"error": "PIN de organizador incorrecto"}, 403)
            with lock:
                state["votes"] = {}
                bump()
                return self.send_json({"ok": True})

        self.send_json({"error": "no encontrado"}, 404)


def open_app(url):
    """Abre la app en su propia ventana (sin pestañas ni barra de direcciones)."""
    if os.name == "nt":
        pf = [os.environ.get(k, "") for k in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA")]
        cands = []
        for base in pf:
            if base:
                cands.append(os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"))
                cands.append(os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"))
        for exe in cands:
            if os.path.isfile(exe):
                try:
                    subprocess.Popen([exe, "--app=" + url, "--new-window", "--autoplay-policy=no-user-gesture-required", "--user-data-dir=" + os.path.join(BASE, ".perfil-app")])
                    return
                except Exception:
                    pass
    webbrowser.open(url)


def make_shortcut():
    """En Windows crea (una vez) el acceso directo 'La Minga Breaking' en el escritorio."""
    if os.name != "nt":
        return
    target = os.path.join(BASE, "Iniciar Windows.bat")
    icon = os.path.join(BASE, "public", "logo.ico")
    q = lambda s: s.replace("'", "''")
    ps = ("$d=[Environment]::GetFolderPath('Desktop');$p=Join-Path $d 'La Minga Breaking.lnk';"
          "$s=(New-Object -ComObject WScript.Shell).CreateShortcut($p);"
          "$s.TargetPath='%s';$s.WorkingDirectory='%s';$s.IconLocation='%s';"
          "$s.WindowStyle=7;$s.Description='La Minga Breaking - Jueces en vivo';$s.Save()"
          % (q(target), q(BASE), q(icon)))
    try:
        subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                       timeout=20, capture_output=True,
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        print("  Acceso directo 'La Minga Breaking' listo en el escritorio.")
    except Exception as e:
        print("  Aviso: no se pudo crear el acceso directo (%s)" % e)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--puerto", type=int, default=8080)
    ap.add_argument("--borrar", action="store_true", help="empieza un evento nuevo")
    ap.add_argument("--sin-navegador", action="store_true")
    ap.add_argument("--acceso-directo", action="store_true", help="vuelve a crear el acceso directo del escritorio")
    a = ap.parse_args()
    load(reset=a.borrar)

    srv = None
    for port in range(a.puerto, a.puerto + 20):
        try:
            srv = ThreadingHTTPServer(("0.0.0.0", port), H)
            break
        except OSError:
            continue
    if not srv:
        print("No se encontró un puerto libre.")
        sys.exit(1)
    srv.daemon_threads = True
    port = srv.server_address[1]
    ips = local_ips()

    line = "=" * 58
    print(line)
    print("  LA MINGA BREAKING  -  Jueces en vivo (sin internet)")
    print(line)
    print("  PIN organizador:  %s" % state["pins"]["admin"])
    print("  PIN jueces:       %s" % state["pins"]["juez"])
    print()
    print("  En este computador:")
    print("    Organizador:  http://localhost:%d/#admin" % port)
    print("    Pantalla:     http://localhost:%d/#pantalla" % port)
    print()
    if ips:
        print("  Celulares de los jueces (conectados a la misma wifi):")
        for ip in ips:
            print("    http://%s:%d/#juez" % (ip, port))
    else:
        print("  No se detectó una red wifi. Conecta este computador a la")
        print("  red del evento (o activa su hotspot) y reinicia el programa.")
    print()
    if a.acceso_directo or not state.get("shortcut"):
        make_shortcut()
        state["shortcut"] = True
        save()
    print("  Esta ventana puede quedar minimizada. Si la cierras, la app se apaga.")
    print("  Para cerrar: boton 'Apagar app' en la Mesa de control, o Ctrl + C")
    print(line, flush=True)

    if not a.sin_navegador:
        threading.Timer(1.0, lambda: open_app("http://localhost:%d/#admin" % port)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    print("\nApp apagada. Los datos quedaron guardados en data.json")


if __name__ == "__main__":
    main()
