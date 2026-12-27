#!/usr/bin/env python3
# Put the SP2GKA front page over the built site and restyle the flasher page.
import re, shutil, sys
out = sys.argv[1]
shutil.copy("sp2gka/index.html", out + "/index.html")
shutil.copytree("sp2gka/img", out + "/img", dirs_exist_ok=True)
p = out + "/flash/index.html"
s = open(p, encoding="utf-8").read()
s = re.sub(r"<header class=\"site-header\">.*?</header>",
           '<header class="site-header"><div class="wrap header-row"><a class="brand" href="../index.html">'
           '<span>SP2GKA <b>Radio</b></span></a><a href="../index.html">← Strona główna</a></div></header>', s, 1, re.S)
# our build's problems are not the upstream project's to answer
s = re.sub(r"<div class=\"wrap footer-help\">.*?</div>", "", s, 1, re.S)
s = re.sub(r"<title>.*?</title>", "<title>Flasher · SP2GKA</title>", s, 1)
s = s.replace("</head>", "<style>.site-header{background:#000;border-bottom:2px solid #00e0d0}"
              ".site-header a,.site-header b{color:#00e0d0}</style></head>", 1)
open(p, "w", encoding="utf-8").write(s)

# The stock flasher orders every image from the upstream build service, which has never heard of this build.
# For the DM-32 it must take the image this site built (firmware/dm32/) instead.
js = out + "/static/js/flasher/app.js"
s = open(js, encoding="utf-8").read()
head = "async function buildImage({ board, flashBoard, ref, features, options, id }, said) {\n"
assert head in s, "flasher changed: buildImage not found"
local = head + """	if (board === "dm32") {
		const base = new URL("../../../firmware/dm32/rfoundry-dm32-v26.12", import.meta.url).href;
		const get = async (url) => {
			const r = await fetch(url, { cache: "no-store" });
			if (!r.ok) throw new Error(`${url}: HTTP ${r.status}`);
			return r;
		};
		const m = await (await get(base + ".json")).json();
		const img = new Uint8Array(await (await get(base + ".bin")).arrayBuffer());
		await verify(m, img, fb(), flashBoard);
		return { manifest: m, image: img, build: "sp2gka-v26.12" };
	}
	if (board !== "dm32") throw new Error("Ta strona ma firmware tylko dla DM-32UV");
"""
open(js, "w", encoding="utf-8").write(s.replace(head, local, 1))

# Offer the DM-32UV only: the flasher draws its radio cards from data/radios.json.
import json
p = out + "/data/radios.json"
d = json.load(open(p, encoding="utf-8"))
d["radios"] = [r for r in d["radios"] if r["id"] == "dm32"]
d["planned"] = []
assert d["radios"], "dm32 missing from radios.json"
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False)
