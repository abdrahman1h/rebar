# ڕێبەر: دۆزینەوەی ڕێگا لە نێوان شارەکانی هەرێمی کوردستان
# هەموو لۆجیکی ئەپەکە بە Python نووسراوە و بە PyScript (MicroPython) لەناو وێبگەڕ کار دەکات.

import math
from pyscript import document, window
from pyscript.ffi import create_proxy, to_js

# ---------------------------------------------------------------- داتا
# id: (ناو، lat، lon، پارێزگا، قەبارە)
CITIES = {
    "erbil": ("هەولێر", 36.19, 44.01, "erbil", 3), "shaqlawa": ("شەقڵاوە", 36.40, 44.32, "erbil", 1),
    "soran": ("سۆران", 36.65, 44.54, "erbil", 2), "choman": ("چۆمان", 36.64, 44.89, "erbil", 1),
    "hajiomaran": ("حاجی ئۆمەران", 36.67, 45.05, "erbil", 1), "koya": ("کۆیە", 36.08, 44.63, "erbil", 2),
    "mergasur": ("مێرگەسۆر", 36.84, 44.31, "erbil", 1), "khabat": ("خەبات", 36.27, 43.67, "erbil", 1),
    "taqtaq": ("تەقتەق", 35.89, 44.59, "erbil", 1), "harir": ("هەریر", 36.55, 44.36, "erbil", 1),
    "sulaymaniyah": ("سلێمانی", 35.56, 45.44, "sul", 3), "ranya": ("ڕانیە", 36.25, 44.88, "sul", 2),
    "qaladiza": ("قەڵادزێ", 36.18, 45.12, "sul", 1), "dukan": ("دووکان", 35.95, 44.95, "sul", 1),
    "penjwen": ("پێنجوێن", 35.62, 45.94, "sul", 1), "chamchamal": ("چەمچەماڵ", 35.53, 44.83, "sul", 2),
    "darbandikhan": ("دەربەندیخان", 35.11, 45.69, "sul", 1), "kalar": ("کەلار", 34.63, 45.32, "sul", 2),
    "kifri": ("کفری", 34.69, 44.96, "sul", 1), "mawat": ("ماوەت", 35.90, 45.42, "sul", 1),
    "bazyan": ("بازیان", 35.60, 45.15, "sul", 1), "arbat": ("عەربەت", 35.42, 45.58, "sul", 1),
    "qaradagh": ("قەرەداغ", 35.31, 45.39, "sul", 1),
    "halabja": ("هەڵەبجە", 35.18, 45.99, "halabja", 2), "saidsadiq": ("سەیدسادق", 35.35, 45.87, "halabja", 1),
    "khurmal": ("خورماڵ", 35.30, 46.05, "halabja", 1), "byara": ("بیارە", 35.23, 46.12, "halabja", 1),
    "duhok": ("دهۆک", 36.87, 42.99, "duhok", 3), "zakho": ("زاخۆ", 37.14, 42.68, "duhok", 2),
    "amadiya": ("ئامێدی", 37.09, 43.49, "duhok", 1), "akre": ("ئاکرێ", 36.74, 43.89, "duhok", 2),
    "semel": ("سێمێل", 36.86, 42.85, "duhok", 1), "bardarash": ("بەردەڕەش", 36.50, 43.59, "duhok", 1),
    "shekhan": ("شێخان", 36.69, 43.35, "duhok", 1), "sarsing": ("سەرسنگ", 37.04, 43.34, "duhok", 1),
    "barzan": ("بارزان", 36.92, 44.05, "duhok", 1), "bamarni": ("بامەڕنێ", 37.12, 43.27, "duhok", 1),
    "kirkuk": ("کەرکووک", 35.47, 44.39, "kirkuk", 3), "altunkupri": ("پردێ", 35.75, 44.14, "kirkuk", 1),
}
# ڕیزبەندی ناسنامەکان (MicroPython پشت بە ڕیزی dict نابەستێت)
CITY_IDS = [
    "erbil", "shaqlawa", "soran", "choman", "hajiomaran", "koya", "mergasur", "khabat", "taqtaq", "harir",
    "sulaymaniyah", "ranya", "qaladiza", "dukan", "penjwen", "chamchamal", "darbandikhan", "kalar", "kifri",
    "mawat", "bazyan", "arbat", "qaradagh", "halabja", "saidsadiq", "khurmal", "byara",
    "duhok", "zakho", "amadiya", "akre", "semel", "bardarash", "shekhan", "sarsing", "barzan", "bamarni",
    "kirkuk", "altunkupri",
]

ROADS = [
    ("zakho", "semel"), ("semel", "duhok"), ("zakho", "bamarni"), ("duhok", "sarsing"), ("sarsing", "amadiya"),
    ("sarsing", "bamarni"), ("amadiya", "bamarni"), ("duhok", "shekhan"), ("shekhan", "akre"),
    ("shekhan", "bardarash"), ("akre", "bardarash"), ("bardarash", "khabat"), ("khabat", "erbil"),
    ("akre", "barzan"), ("barzan", "mergasur"), ("mergasur", "soran"), ("erbil", "shaqlawa"),
    ("shaqlawa", "harir"), ("harir", "soran"), ("soran", "choman"), ("choman", "hajiomaran"),
    ("erbil", "koya"), ("erbil", "altunkupri"), ("altunkupri", "kirkuk"), ("koya", "taqtaq"),
    ("taqtaq", "kirkuk"), ("koya", "ranya"), ("ranya", "qaladiza"), ("ranya", "dukan"),
    ("dukan", "sulaymaniyah"), ("qaladiza", "mawat"), ("mawat", "sulaymaniyah"), ("dukan", "chamchamal"),
    ("kirkuk", "chamchamal"), ("chamchamal", "bazyan"), ("bazyan", "sulaymaniyah"),
    ("sulaymaniyah", "penjwen"), ("sulaymaniyah", "arbat"), ("arbat", "saidsadiq"), ("saidsadiq", "halabja"),
    ("halabja", "khurmal"), ("khurmal", "byara"), ("saidsadiq", "penjwen"), ("arbat", "darbandikhan"),
    ("darbandikhan", "kalar"), ("kalar", "kifri"), ("kifri", "kirkuk"), ("chamchamal", "kalar"),
    ("sulaymaniyah", "qaradagh"), ("qaradagh", "darbandikhan"), ("shaqlawa", "koya"),
]

PEAKS = [
    ("هەڵگورد", 36.72, 44.86, 1.25), ("قەندیل", 36.30, 45.18, 1.15), ("سەفین", 36.36, 44.26, 0.8),
    ("گارە", 37.00, 43.38, 0.95), ("پیرەمەگروون", 35.78, 45.20, 0.8), ("متین", 37.10, 43.75, 0.9),
    ("هەورامان", 35.25, 46.20, 0.9), ("ئەزمڕ", 35.62, 45.55, 0.55),
]
RIVERS = [
    [(37.02, 44.35), (36.93, 44.08), (36.80, 43.92), (36.56, 43.76), (36.30, 43.60), (36.02, 43.36)],  # زێی گەورە
    [(36.28, 45.22), (36.13, 45.02), (36.00, 44.93), (35.88, 44.63), (35.74, 44.26), (35.55, 43.85)],  # زێی بچووک
    [(35.36, 46.02), (35.22, 45.86), (35.12, 45.70), (34.88, 45.50), (34.60, 45.30)],                  # سیروان
]
GOV = {"erbil": "#b4533c", "sul": "#2e7d7a", "duhok": "#6e4e9e", "halabja": "#7c8b2e", "kirkuk": "#56707f"}


def js_round(x):
    """وەک Math.round لە JavaScript (نیوە بۆ سەرەوە)."""
    return int(math.floor(x + 0.5))


# ڕیزکردنی ناوە کوردییەکان بە ڕێسای زمانی کوردی (Intl.Collator)
_collator = window.Intl.Collator.new("ckb")


def sort_by_name(items, name_of):
    out = []
    for it in items:
        i = len(out)
        while i > 0 and _collator.compare(name_of(out[i - 1]), name_of(it)) > 0:
            i -= 1
        out.insert(i, it)
    return out


# ---------------------------------------------------------------- جیۆمەتری
LON0, LON1, LAT0, LAT1, W, H, PAD = 42.45, 46.35, 34.45, 37.35, 1000, 760, 40
KY = (H - 2 * PAD) / (LAT1 - LAT0)
KX = KY * math.cos(35.9 * math.pi / 180)
X0 = (W - (LON1 - LON0) * KX) / 2 - 40


def proj(lat, lon):
    return (X0 + (lon - LON0) * KX, PAD + (LAT1 - lat) * KY)


def P(cid):
    c = CITIES[cid]
    return proj(c[1], c[2])


def haversine(a, b):
    R = 6371
    la1, lo1 = CITIES[a][1], CITIES[a][2]
    la2, lo2 = CITIES[b][1], CITIES[b][2]
    d_la = (la2 - la1) * math.pi / 180
    d_lo = (lo2 - lo1) * math.pi / 180
    h = math.sin(d_la / 2) ** 2 + math.cos(la1 * math.pi / 180) * math.cos(la2 * math.pi / 180) * math.sin(d_lo / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))


# گراف: لیستی دراوسێکان + درێژی هەر ڕێگایەک
ADJ = {c: [] for c in CITY_IDS}
EDGE = {}
for a, b in ROADS:
    km = js_round(haversine(a, b) * 1.3)
    ADJ[a].append((b, km))
    ADJ[b].append((a, km))
    EDGE[a + "|" + b] = km
    EDGE[b + "|" + a] = km
for c in CITY_IDS:
    ADJ[c] = sort_by_name(ADJ[c], lambda e: CITIES[e[0]][0])


def path_km(p):
    return sum(EDGE[p[i - 1] + "|" + p[i]] for i in range(1, len(p)))


# ---------------------------------------------------------------- ئەلگۆریتمەکان
def bfs(start, goal):
    """گەڕانی پانی (Breadth-First Search): کەمترین ژمارەی ڕێگا."""
    parent = {start: None}
    level = {start: 0}
    events = []
    queue = [start]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head += 1                         # FIFO
        events.append(("deq", cur))
        if cur == goal:
            break
        for nxt, _km in ADJ[cur]:
            if nxt not in parent:
                parent[nxt] = cur
                level[nxt] = level[cur] + 1
                queue.append(nxt)
                events.append(("disc", nxt, cur, level[nxt]))
    path = []
    if goal in parent:
        c = goal
        while c is not None:
            path.append(c)
            c = parent[c]
        path.reverse()
    return events, path


def dijkstra(start, goal):
    """Dijkstra: کورترین دووری بە کیلۆمەتر."""
    INF = float("inf")
    dist = {c: INF for c in CITY_IDS}
    parent = {start: None}
    done = set()
    dist[start] = 0
    while True:
        u = None
        for c in CITY_IDS:
            if c not in done and (u is None or dist[c] < dist[u]):
                u = c
        if u is None or dist[u] == INF:
            break
        done.add(u)
        if u == goal:
            break
        for nxt, km in ADJ[u]:
            if dist[u] + km < dist[nxt]:
                dist[nxt] = dist[u] + km
                parent[nxt] = u
    path = []
    if dist[goal] < INF:
        c = goal
        while c is not None:
            path.append(c)
            c = parent[c]
        path.reverse()
    return path, dist[goal]


# ---------------------------------------------------------------- یارمەتیدەرەکانی DOM
NS = "http://www.w3.org/2000/svg"


def el(i):
    return document.getElementById(i)


svg = el("map")


def mk(tag, attrs, parent=None):
    e = document.createElementNS(NS, tag)
    for k in attrs:
        e.setAttribute(k, str(attrs[k]))
    (parent or svg).appendChild(e)
    return e


def on(target, event, fn, opts=None):
    proxy = create_proxy(fn)
    if opts is None:
        target.addEventListener(event, proxy)
    else:
        target.addEventListener(event, proxy, to_js(opts))
    return proxy


def later(fn, ms):
    return window.setTimeout(create_proxy(fn), ms)


def each(nodelist):
    return [nodelist.item(i) for i in range(nodelist.length)]


def f1(x):
    return "{:.1f}".format(x)


# ---------------------------------------------------------------- کێشانی نەخشە
mk("rect", {"x": -2000, "y": -2000, "width": 5000, "height": 5000, "fill": "#f8faf7"})
g_terrain = mk("g", {})
g_roads = mk("g", {})
g_dj = mk("g", {})
g_km = mk("g", {})
g_fx = mk("g", {})
g_cities = mk("g", {})

_seed = [7]


def rnd():
    _seed[0] = (_seed[0] * 16807) % 2147483647
    return _seed[0] / 2147483647


# بازنەی چیاکان (نزیکەیی)
for name, lat, lon, s in PEAKS:
    cx, cy = proj(lat, lon)
    ph = [rnd() * 6, rnd() * 6, rnd() * 6]
    for k in range(1, 8):
        r = k * 11 * s
        parts = []
        for t in range(65):
            a = t / 64 * math.pi * 2
            rr = r * (1 + 0.18 * math.sin(3 * a + ph[0]) + 0.1 * math.sin(5 * a + ph[1] + k * 0.3)
                      + 0.06 * math.sin(2 * a + ph[2]))
            parts.append(("L" if t else "M") + f1(cx + rr * math.cos(a) * 1.25) + "," + f1(cy + rr * math.sin(a) * 0.8))
        mk("path", {"d": "".join(parts) + "Z", "class": "contour" + (" major" if k % 3 == 0 else "")}, g_terrain)
    mk("text", {"x": cx, "y": cy + 4, "text-anchor": "middle", "class": "peak"}, g_terrain).textContent = "▲ " + name


def line_path(pts):
    out = []
    for i, (lat, lon) in enumerate(pts):
        x, y = proj(lat, lon)
        out.append(("L" if i else "M") + f1(x) + "," + f1(y))
    return "".join(out)


for r in RIVERS:
    mk("path", {"d": line_path(r), "class": "river"}, g_terrain)


def blob(lat, lon, rx, ry, rot):
    cx, cy = proj(lat, lon)
    parts = []
    for t in range(41):
        a = t / 40 * math.pi * 2
        w = 1 + 0.15 * math.sin(3 * a + rot)
        x, y = rx * w * math.cos(a), ry * w * math.sin(a)
        parts.append(("L" if t else "M") + f1(cx + x * math.cos(rot) - y * math.sin(rot)) + ","
                     + f1(cy + x * math.sin(rot) + y * math.cos(rot)))
    return "".join(parts) + "Z"


mk("path", {"d": blob(36.03, 44.93, 20, 8, -0.6), "class": "lake"}, g_terrain)  # دووکان
mk("path", {"d": blob(35.20, 45.76, 14, 6, -0.9), "class": "lake"}, g_terrain)  # دەربەندیخان

road_el, dj_el = {}, {}
for a, b in ROADS:
    x1, y1 = P(a)
    x2, y2 = P(b)
    pos = {"x1": x1, "y1": y1, "x2": x2, "y2": y2}
    mk("line", dict(pos, **{"class": "road"}), g_roads)
    d = mk("line", dict(pos, **{"class": "road-dj"}), g_dj)
    rc = mk("line", dict(pos, **{"class": "road-core"}), g_roads)
    dj_el[a + "|" + b] = dj_el[b + "|" + a] = d
    road_el[a + "|" + b] = road_el[b + "|" + a] = rc
    mk("text", {"x": (x1 + x2) / 2, "y": (y1 + y2) / 2 - 5, "class": "km", "text-anchor": "middle"},
       g_km).textContent = str(EDGE[a + "|" + b])


class CityView:
    def __init__(self, cid):
        name, _lat, _lon, gov, size = CITIES[cid]
        x, y = P(cid)
        self.x, self.y, self.size = x, y, size
        self.r = 10 if size == 3 else 7 if size == 2 else 5
        self.g = mk("g", {"class": "city", "tabindex": 0, "role": "button", "aria-label": name}, g_cities)
        self.ring = mk("circle", {"cx": x, "cy": y, "r": self.r + 6, "fill": "none", "stroke": "none",
                                  "stroke-width": 3}, self.g)
        self.dot = mk("circle", {"cx": x, "cy": y, "r": self.r, "fill": GOV[gov], "stroke": "#fff",
                                 "stroke-width": 2.5}, self.g)
        self.lv = mk("text", {"x": x, "y": y + 3.5, "text-anchor": "middle", "class": "lv"}, self.g)
        self.lab = mk("text", {"x": x, "y": y - self.r - 7, "text-anchor": "middle",
                               "class": "n" + (" cap" if size == 3 else "")}, self.g)
        self.lab.textContent = name

        def click(e):
            if not state["moved"]:
                pick(cid)

        def key(e):
            if e.key == "Enter" or e.key == " ":
                e.preventDefault()
                pick(cid)

        on(self.g, "click", click)
        on(self.g, "keydown", key)


# دۆخی گشتی ئەپەکە
state = {"pick_turn": "from", "busy": False, "timers": [], "routes": {}, "showing": "bfs", "moved": False}
city_el = {cid: CityView(cid) for cid in CITY_IDS}

# ---------------------------------------------------------------- هەڵبژاردنی شار
for s in ("from", "to"):
    sel = el(s)
    for cid in sort_by_name(CITY_IDS, lambda c: CITIES[c][0]):
        o = document.createElement("option")
        o.value = cid
        o.textContent = CITIES[cid][0]
        sel.appendChild(o)
el("from").value = "zakho"
el("to").value = "halabja"


def set_status(msg, cls=""):
    s = el("status")
    s.className = "msg" + (" " + cls if cls else "")
    s.textContent = msg


def set_busy(b):
    state["busy"] = b
    for i in ("btnBFS", "btnDJ", "btnSwap", "from", "to"):
        el(i).disabled = b


def delay():
    return [0, 720, 540, 420, 320, 240, 170, 120, 80, 45, 15][int(el("speed").value)]


REDUCED = window.matchMedia("(prefers-reduced-motion: reduce)").matches


def sync_result(*_):
    r = state["routes"]
    el("resultRow").hidden = not ("bfs" in r or "dj" in r)


def mark_ends():
    city_el[el("from").value].ring.setAttribute("stroke", "#1d4a38")
    city_el[el("to").value].ring.setAttribute("stroke", "#c4122f")


def clear_all():
    later(sync_result, 0)
    for t in state["timers"]:
        window.clearTimeout(t)
    state["timers"] = []
    state["routes"] = {}
    for e in road_el.values():
        e.setAttribute("class", "road-core")
    for e in dj_el.values():
        e.setAttribute("class", "road-dj")
    for c in city_el.values():
        c.ring.setAttribute("stroke", "none")
        c.lv.textContent = ""
        c.dot.setAttribute("stroke", "#fff")
    lod()
    g_fx.innerHTML = ""
    el("levels").innerHTML = ""
    el("levelsBox").hidden = True
    el("trip").innerHTML = ""
    el("tabs").style.display = "none"
    el("tripEmpty").hidden = False
    el("bfsKm").textContent = "–"
    el("djKm").textContent = "–"
    el("bfsSub").textContent = "کەمترین ژمارەی ڕێگا"
    el("djSub").textContent = "کورترین دووری"


def pick(cid):
    if state["busy"]:
        return
    el(state["pick_turn"]).value = cid
    state["pick_turn"] = "to" if state["pick_turn"] == "from" else "from"
    clear_all()
    mark_ends()
    name = CITIES[cid][0]
    if state["pick_turn"] == "to":
        set_status("دەستپێک: " + name + ". ئێستا شاری مەبەست هەڵبژێرە.")
    else:
        set_status("مەبەست: " + name + ". ئێستا یەکێک لە دوگمەکان دابگرە.")


def on_select_change(e):
    clear_all()
    mark_ends()


on(el("from"), "change", on_select_change)
on(el("to"), "change", on_select_change)


def swap(e):
    a = el("from").value
    el("from").value = el("to").value
    el("to").value = a
    clear_all()
    mark_ends()


on(el("btnSwap"), "click", swap)

# ---------------------------------------------------------------- پیشاندانی ڕێگاکان
def draw_routes():
    routes = state["routes"]
    for e in road_el.values():
        e.setAttribute("class", "road-core")
    for e in dj_el.values():
        e.setAttribute("class", "road-dj")
    if "bfs" in routes:
        p = routes["bfs"]
        for i in range(1, len(p)):
            road_el[p[i - 1] + "|" + p[i]].setAttribute("class", "road-core bfs")
    if "dj" in routes:
        p = routes["dj"]
        for i in range(1, len(p)):
            dj_el[p[i - 1] + "|" + p[i]].setAttribute("class", "road-dj on")
    mark_ends()
    lod()


def render_trip():
    routes = state["routes"]
    has = [k for k in ("bfs", "dj") if k in routes]
    if not has:
        return
    el("tripEmpty").hidden = True
    if state["showing"] not in routes:
        state["showing"] = has[0]
    showing = state["showing"]
    el("tabs").style.display = "flex" if len(has) == 2 else "none"
    for b in each(document.querySelectorAll("#tabs button")):
        b.setAttribute("aria-pressed", "true" if b.dataset.r == showing else "false")
    p = routes[showing]
    other = routes.get("dj" if showing == "bfs" else "bfs")
    col = "#e5a400" if showing == "bfs" else "#c4122f"
    items = []
    for i, c in enumerate(p):
        if i:
            leg = str(EDGE[p[i - 1] + "|" + c]) + " کم لە " + CITIES[p[i - 1]][0] + "ەوە"
        else:
            leg = "دەستپێک"
        diff = ' class="diff"' if other and c not in other else ""
        items.append("<li" + diff + ' style="--c:' + col + '">' + CITIES[c][0]
                     + '<span class="leg">' + leg + "</span></li>")
    el("trip").innerHTML = "".join(items)


def make_tab_handler(b):
    def handler(e):
        state["showing"] = b.dataset.r
        render_trip()
    return handler


for _b in each(document.querySelectorAll("#tabs button")):
    on(_b, "click", make_tab_handler(_b))


def ripple(cid):
    if REDUCED:
        return
    c = city_el[cid]
    r = mk("circle", {"cx": c.x, "cy": c.y, "r": c.r + 4, "class": "ripple"}, g_fx)
    later(lambda: r.remove(), 950)


def route_text(p):
    return str(len(p) - 1) + " ڕێگا، " + str(len(p) - 2) + " وێستگە"


def km_html(km):
    return str(km) + " <small>km</small>"


def compare():
    later(sync_result, 0)
    b = state["routes"].get("bfs")
    d = state["routes"].get("dj")
    if b and d:
        kb, kd = path_km(b), path_km(d)
        if b == d:
            set_status("هەردوو ئەلگۆریتم هەمان ڕێگایان دۆزییەوە.", "ok")
        else:
            if len(b) == len(d):
                hops = "هەردووکیان " + str(len(b) - 1) + " ڕێگایان هەیە"
            else:
                hops = "BFS " + str(len(b) - 1) + " ڕێگای هەیە و Dijkstra " + str(len(d) - 1)
            set_status("ڕێگاکان جیاوازن. " + hops + "، بەڵام ڕێگای Dijkstra " + str(kb - kd)
                       + " کم کورترە. ئەو شارانەی بە ئەستوور نووسراون تەنها لە یەکێک لە ڕێگاکاندان.", "ok")
    elif b:
        set_status("BFS ڕێگایەکی " + str(len(b) - 1) + " هەنگاوی دۆزییەوە. Dijkstra تاقی بکەرەوە بۆ بەراورد.", "ok")
    elif d:
        set_status("Dijkstra کورترین ڕێگای " + str(path_km(d)) + " کم دۆزییەوە. BFS تاقی بکەرەوە بۆ بەراورد.", "ok")


SAME_CITY = "دەستپێک و مەبەست هەمان شارن. شارێکی تر هەڵبژێرە."


def run_bfs(e=None):
    s, g = el("from").value, el("to").value
    if s == g:
        set_status(SAME_CITY, "bad")
        return
    old = state["routes"].get("dj")
    keep_dj = old if old and old[0] == s and old[-1] == g else None
    dj_txt = (el("djKm").innerHTML, el("djSub").textContent)
    clear_all()
    mark_ends()
    set_busy(True)
    if keep_dj:
        state["routes"]["dj"] = keep_dj
        el("djKm").innerHTML = dj_txt[0]
        el("djSub").textContent = dj_txt[1]
    events, path = bfs(s, g)
    set_status("BFS ئاستاو ئاست دەگەڕێت…")
    levels = {}
    city_el[s].lv.textContent = "0"
    ripple(s)

    def show_event(ev):
        def step():
            if ev[0] == "deq":
                city_el[ev[1]].dot.setAttribute("stroke", "#e5a400")
                return
            _, c, frm, lv = ev
            road_el[frm + "|" + c].setAttribute("class", "road-core explored")
            city_el[c].lv.textContent = str(lv)
            ripple(c)
            levels.setdefault(lv, []).append(CITIES[c][0])
            el("levelsBox").hidden = False
            html = "<div><b>ئاستی 0</b>" + CITIES[s][0] + "</div>"
            for l in sorted(levels):
                html += "<div><b>ئاستی " + str(l) + "</b>" + "، ".join(levels[l]) + "</div>"
            el("levels").innerHTML = html
        return step

    t = 0
    for ev in events:
        if ev[0] == "disc":
            t += delay()
        state["timers"].append(later(show_event(ev), t))

    def finish():
        for c in city_el.values():
            c.dot.setAttribute("stroke", "#fff")
        for e2 in road_el.values():
            e2.setAttribute("class", "road-core")
        state["routes"]["bfs"] = path
        state["showing"] = "bfs"
        draw_routes()
        render_trip()
        set_busy(False)
        el("bfsKm").innerHTML = km_html(path_km(path))
        el("bfsSub").textContent = route_text(path)
        compare()

    state["timers"].append(later(finish, t + delay() + 200))


def run_dj(e=None):
    s, g = el("from").value, el("to").value
    if s == g:
        set_status(SAME_CITY, "bad")
        return
    old = state["routes"].get("bfs")
    keep_bfs = old if old and old[0] == s and old[-1] == g else None
    bfs_txt = (el("bfsKm").innerHTML, el("bfsSub").textContent)
    clear_all()
    mark_ends()
    if keep_bfs:
        state["routes"]["bfs"] = keep_bfs
        el("bfsKm").innerHTML = bfs_txt[0]
        el("bfsSub").textContent = bfs_txt[1]
        el("levelsBox").hidden = True
    path, km = dijkstra(s, g)
    state["routes"]["dj"] = path
    state["showing"] = "dj"
    el("djKm").innerHTML = km_html(km)
    el("djSub").textContent = route_text(path)
    draw_routes()
    render_trip()
    compare()


on(el("btnBFS"), "click", run_bfs)
on(el("btnDJ"), "click", run_dj)

# ---------------------------------------------------------------- جووڵاندن و زووم
BOX = (55, 22, 815, 700)  # x, y, w, h


def box_aspect():
    r = svg.getBoundingClientRect()
    return (r.height or 760) / (r.width or 1000)


def home():
    A = box_aspect()
    bx, by, bw, bh = BOX
    w = bw
    h = w * A
    if h < bh:
        h = bh
        w = h / A
    return {"x": bx + bw / 2 - w / 2, "y": by + bh / 2 - h / 2, "w": w, "h": h}


vb = home()


def apply_vb():
    svg.setAttribute("viewBox", "{} {} {} {}".format(vb["x"], vb["y"], vb["w"], vb["h"]))
    lod()


def lod():
    """ئاستی وردەکاری: قەبارەی نووسین و خاڵەکان بەپێی زووم."""
    px = svg.getBoundingClientRect().width or 1000
    f = vb["w"] / px
    svg.style.setProperty("--f", "{:.2f}".format(max(0.6, min(f, 2.2))))
    routes = state["routes"]
    on_route = set(routes.get("bfs", []) + routes.get("dj", []) + [el("from").value, el("to").value])
    any_route = bool(routes)
    rs = max(1, min(f, 1.8))
    for cid, c in city_el.items():
        screen = 16 if c.size == 3 else 13.5 if c.size == 2 else 12
        c.lab.setAttribute("font-size", f1(screen * f))
        r = c.r * rs + (1.5 * rs if (cid in on_route and any_route) else 0)
        c.dot.setAttribute("r", f1(r))
        c.ring.setAttribute("r", f1(r + 6 * rs))
        c.lv.setAttribute("font-size", f1(9.5 * rs))
        c.lv.setAttribute("y", f1(c.y + 3.3 * rs))
        c.lab.setAttribute("y", f1(c.y - r - 6 * rs))
        c.lab.style.display = "" if (c.size >= 2 or f < 1.45 or cid in on_route) else "none"
    g_km.style.display = "none" if f > 1.45 else ""
    for t in each(g_km.querySelectorAll("text")):
        t.setAttribute("font-size", f1(10 * f))
    for t in each(g_terrain.querySelectorAll(".peak")):
        t.setAttribute("font-size", f1(11 * f))
        t.style.display = "none" if f > 1.6 else ""


def zoom(fz, cx=None, cy=None):
    if cx is None:
        cx = vb["x"] + vb["w"] / 2
    if cy is None:
        cy = vb["y"] + vb["h"] / 2
    A = vb["h"] / vb["w"]
    nw = min(W * 1.2, max(W / 6, vb["w"] * fz))
    nh = nw * A
    vb["x"] = cx - (cx - vb["x"]) * nw / vb["w"]
    vb["y"] = cy - (cy - vb["y"]) * nh / vb["h"]
    vb["w"], vb["h"] = nw, nh
    apply_vb()


def zoom_fit(e):
    vb.update(home())
    apply_vb()


on(el("zIn"), "click", lambda e: zoom(0.7))
on(el("zOut"), "click", lambda e: zoom(1 / 0.7))
on(el("zFit"), "click", zoom_fit)

_last_size = [""]


def on_resize(*_):
    r = svg.getBoundingClientRect()
    key = str(js_round(r.width)) + "x" + str(js_round(r.height))
    if key == _last_size[0] or not r.width:
        return
    first = not _last_size[0]
    _last_size[0] = key
    if first:
        vb.update(home())
    else:
        cy = vb["y"] + vb["h"] / 2
        vb["h"] = vb["w"] * r.height / r.width
        vb["y"] = cy - vb["h"] / 2
    apply_vb()


window.ResizeObserver.new(create_proxy(on_resize)).observe(svg)


def to_svg(x, y):
    r = svg.getBoundingClientRect()
    return (vb["x"] + (x - r.left) / r.width * vb["w"], vb["y"] + (y - r.top) / r.height * vb["h"])


def on_wheel(e):
    e.preventDefault()
    x, y = to_svg(e.clientX, e.clientY)
    zoom(0.85 if e.deltaY < 0 else 1 / 0.85, x, y)


on(svg, "wheel", on_wheel, {"passive": False})

pointers = {}       # pointerId -> (x, y)
gesture = {"drag": None, "pinch": None}


def dist2(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)


def on_pdown(e):
    pointers[e.pointerId] = (e.clientX, e.clientY)
    state["moved"] = False
    if len(pointers) == 1:
        gesture["drag"] = {"x": e.clientX, "y": e.clientY, "vx": vb["x"], "vy": vb["y"]}
    if len(pointers) == 2:
        a, b = list(pointers.values())
        gesture["pinch"] = {"d": dist2(a, b), "w": vb["w"]}
        gesture["drag"] = None


def on_pmove(e):
    if e.pointerId not in pointers:
        return
    pointers[e.pointerId] = (e.clientX, e.clientY)
    r = svg.getBoundingClientRect()
    pinch = gesture["pinch"]
    if pinch and len(pointers) == 2:
        a, b = list(pointers.values())
        d = dist2(a, b)
        x, y = to_svg((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        zoom((pinch["w"] * pinch["d"] / d) / vb["w"], x, y)
        state["moved"] = True
        return
    drag = gesture["drag"]
    if drag:
        if abs(e.clientX - drag["x"]) + abs(e.clientY - drag["y"]) > 5:
            state["moved"] = True
            svg.classList.add("drag")
            if not svg.hasPointerCapture(e.pointerId):
                svg.setPointerCapture(e.pointerId)
        if state["moved"]:
            vb["x"] = drag["vx"] - (e.clientX - drag["x"]) / r.width * vb["w"]
            vb["y"] = drag["vy"] - (e.clientY - drag["y"]) / r.height * vb["h"]
            apply_vb()


def reset_moved():
    state["moved"] = False


def on_pup(e):
    pointers.pop(e.pointerId, None)
    if len(pointers) < 2:
        gesture["pinch"] = None
    if not pointers:
        gesture["drag"] = None
        svg.classList.remove("drag")
        later(reset_moved, 0)


on(svg, "pointerdown", on_pdown)
on(svg, "pointermove", on_pmove)
on(svg, "pointerup", on_pup)
on(svg, "pointercancel", on_pup)

mark_ends()

# ---------------------------------------------------------------- پانێڵی خوارەوە (مۆبایل)
sheet = el("sheet")
grab = el("grab")
root_style = document.documentElement.style


def wide():
    return window.matchMedia("(min-width:900px)").matches


def set_peek(*_):
    h = el("peek").offsetHeight + grab.offsetHeight
    root_style.setProperty("--peek", str(h) + "px")


window.ResizeObserver.new(create_proxy(set_peek)).observe(el("peek"))
set_peek()


def open_sheet(o):
    sheet.classList.toggle("open", o)


sheet_drag = {"d": None}


def g_down(e):
    if wide():
        return
    sheet_drag["d"] = {"y": e.clientY, "open": sheet.classList.contains("open"), "moved": False}
    grab.setPointerCapture(e.pointerId)
    sheet.classList.add("dragging")


def g_move(e):
    sd = sheet_drag["d"]
    if not sd:
        return
    dy = e.clientY - sd["y"]
    if abs(dy) > 4:
        sd["moved"] = True
    full = sheet.offsetHeight
    peek = float(window.getComputedStyle(document.documentElement).getPropertyValue("--peek").replace("px", "") or 0)
    base = 0 if sd["open"] else full - peek
    y = max(0, min(full - peek, base + dy))
    sheet.style.transform = "translateY(" + str(y) + "px)"


def g_up(e):
    sd = sheet_drag["d"]
    if not sd:
        return
    dy = e.clientY - sd["y"]
    sheet.classList.remove("dragging")
    sheet.style.transform = ""
    if not sd["moved"]:
        open_sheet(not sd["open"])
    else:
        open_sheet(True if dy < -50 else False if dy > 50 else sd["open"])
    sheet_drag["d"] = None


def g_key(e):
    if e.key == "Enter" or e.key == " ":
        e.preventDefault()
        open_sheet(not sheet.classList.contains("open"))


on(grab, "pointerdown", g_down)
on(grab, "pointermove", g_move)
on(grab, "pointerup", g_up)
on(grab, "pointercancel", g_up)
on(grab, "keydown", g_key)

# ---------------------------------------------------------------- شاشەی ڕوونکردنەوە
learn = el("learn")
learn_state = {"pushed": False}


def show_learn(s):
    learn.classList.toggle("show", s)
    learn.setAttribute("aria-hidden", "false" if s else "true")
    if s:
        try:
            window.history.pushState(to_js({"learn": 1}), "")
            learn_state["pushed"] = True
        except Exception:
            pass


def close_learn(e):
    if learn_state["pushed"]:
        window.history.back()
    else:
        show_learn(False)


def on_popstate(e):
    learn_state["pushed"] = False
    show_learn(False)


on(el("btnLearn"), "click", lambda e: show_learn(True))
on(el("btnLearn2"), "click", lambda e: show_learn(True))
on(el("btnClose"), "click", close_learn)
on(document.defaultView, "popstate", on_popstate)

# ---------------------------------------------------------------- دابەزاندن وەک ئەپ (PWA)
install = {"evt": None}


def on_before_install(e):
    e.preventDefault()
    install["evt"] = e
    el("btnInstall").style.display = "inline-block"


def on_install_click(e):
    if not install["evt"]:
        return
    install["evt"].prompt()
    install["evt"] = None
    el("btnInstall").style.display = "none"


on(document.defaultView, "beforeinstallprompt", on_before_install)
on(el("btnInstall"), "click", on_install_click)

host = window.location.hostname
if (window.Reflect.has(window.navigator, "serviceWorker") and window.location.protocol == "https:"
        and "claude" not in host and "anthropic" not in host):
    window.navigator.serviceWorker.register("sw.js").catch(create_proxy(lambda err: None))

# ---------------------------------------------------------------- ئامادەیە
el("boot").classList.add("done")
