"""Crea exclusivamente el backlog inicial acordado. Seguro de repetir; preserva el historial."""
from pathlib import Path
import json
import os
import re
import time
import urllib.request
import urllib.error

REPO = os.environ.get("GITHUB_REPOSITORY")
if REPO != "GenesisValdebenito/CaffeMap-Chile":
    raise SystemExit("Repositorio inesperado; no se harán cambios.")
TOKEN = os.environ.get("GH_TOKEN")
if not TOKEN:
    raise SystemExit("GH_TOKEN requerido.")
BASE = f"https://api.github.com/repos/{REPO}"
ISSUES = json.loads((Path(__file__).resolve().parents[1] / "docs/backlog/issues.json").read_text(encoding="utf8"))
COLORS = {"type:feature":"0E8A16","type:bug":"D73A4A","type:tech":"1D76DB","type:docs":"0075CA",
          "priority:P0":"B60205","priority:P1":"FBCA04","priority:P2":"C2E0C6"}
def request(path, data=None):
    url = BASE + path
    headers = {"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json",
               "X-GitHub-Api-Version": "2022-11-28", "Content-Type": "application/json"}
    req = urllib.request.Request(url, data=None if data is None else json.dumps(data).encode(), headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"GitHub API {e.code} en {path}: {e.read().decode(errors='replace')}") from e

def list_all(path):
    result=[]
    for page in range(1, 101):
        sep = "&" if "?" in path else "?"
        data = request(f"{path}{sep}per_page=100&page={page}")
        result.extend(data)
        if len(data)<100:
            return result
    raise RuntimeError("Lista demasiado extensa: abortando para evitar duplicados.")

assert len(ISSUES)==43 and len({x["id"] for x in ISSUES})==43
labels = {x["name"] for x in list_all("/labels")}
for label in sorted({l for i in ISSUES for l in i["labels"]} | {"type:bug", "type:docs"}):
    if label not in labels:
        request("/labels", {"name":label,"color":COLORS.get(label,"BFDADC"),"description":"CaffeMap · gestión del backlog"})
        print("Etiqueta creada:", label, flush=True)
        time.sleep(0.3)
milestones = {x["title"]:x["number"] for x in list_all("/milestones?state=all")}
for title in dict.fromkeys(x["milestone"] for x in ISSUES):
    if title not in milestones:
        new=request("/milestones", {"title":title,"description":"Roadmap técnico y funcional de CaffeMap Chile"})
        milestones[title]=new["number"]
        print("Milestone creado:",new["number"],title,flush=True)
        time.sleep(0.3)
existing={}
for issue in list_all("/issues?state=all"):
    match=re.match(r"^\[(CM-\d+)\]",issue["title"])
    if match and "pull_request" not in issue:
        existing[match.group(1)]=issue["number"]
for item in ISSUES:
    if item["id"] in existing:
        print("Ya existe:",item["id"],f"#{existing[item['id']]}",flush=True)
        continue
    deps=[f"#{existing[x]} ({x})" for x in item["dependencies"] if x in existing]
    body=item["body"]
    if deps:
        body += "\n## Issues de los que depende\n" + "\n".join(f"- {d}" for d in deps) + "\n"
    created=request("/issues", {"title":item["title"],"body":body,"labels":item["labels"],"milestone":milestones[item["milestone"]]})
    existing[item["id"]]=created["number"]
    print("Issue creado:",item["id"],f"#{created['number']}",flush=True)
    time.sleep(0.4)
print("Backlog inicial verificado:",len([x for x in ISSUES if x["id"] in existing]),"de",len(ISSUES),flush=True)
