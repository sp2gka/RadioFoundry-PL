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
