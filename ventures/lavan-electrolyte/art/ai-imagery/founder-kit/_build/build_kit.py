# Generates ../KIT.md and ../kit.html from shots.py and the files in ../refs/.
import os, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from shots import SHOTS, VIDEOS, DAYS, LOCK, LOOK
KIT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
refs = sorted(os.listdir(os.path.join(KIT, 'refs')))
def refs_for(sid): return [r for r in refs if r.startswith(sid + '_')]
def full(s): return f"{s['prompt']} {LOCK} {LOOK}"

INTRO = {
 'title': 'Lavan concept imagery: founder kit for Gemini and Flow',
 'status': 'Art Director, 2026-12-07. Internal concept work only (decision 2026-12-07, AI imagery for internal concepts). Pack shown is the placeholder "maximus" carton.',
}
SETUP = [
 "Use a personal Google account. Gemini app: gemini.google.com (or the phone app), image tool / \"Create image\". Flow: labs.google/flow, start a new project.",
 "Quotas are what you reported: about 20 image generations or edits a day in the free Gemini app (Nano Banana 2), about 50 free Flow credits a day (Nano Banana Pro and Veo). Not verified by us; check the credit cost Flow shows on the Generate button before each run.",
 "Optional privacy step: in Gemini, Settings, Activity, turn \"Keep Activity\" off before uploading. Google says it may still keep chats for a short time. We only upload the placeholder pack, so this is a nice-to-have, not a blocker.",
 "One new chat (Gemini) or one project (Flow) per shot, so earlier pictures do not leak into the next shot.",
]
HOWTO = [
 "Open the shot's refs below (folder refs/, files start with the shot ID). Attach all of them.",
 "Copy the prompt with the button (or from KIT.md) and paste it as is. Generate.",
 "Repeat until you have the number of tries listed (in Gemini, \"Redo\" or paste again in the same chat).",
 "Pick the best try and paste a follow-up edit in the same chat. Follow-ups only change the thing named.",
 "Download each keeper with the app's download button (full size). Do not screenshot. Name it as in \"Hand back\" below.",
]
HANDBACK = [
 "Name: shot ID, try number, tool letter. Examples: S01_t2_G.png (Gemini, try 2), S01_t2e1_G.png (first follow-up on try 2), S04_t1_F.png (Flow), V1_t1_F.mp4 (video).",
 "Put every keeper in one Google Drive folder named lavan-concept-ai. Put your favourites in a subfolder named picks. Tell the CEO when a day is uploaded. We read the folder through the Drive connector. Small batches can also be attached in the chat.",
 "Download originals only. They carry Google's invisible SynthID mark and file metadata, and the free tier may add a small visible sparkle mark in a corner. Leave both as they are; do not crop, edit or re-save. Our internal label (\"AI concept, not a photograph\") goes on in our build.",
 "Do not upload the outputs anywhere else, and do not post them.",
]
NOTES = [
 "Terms: on the free consumer tier Google's privacy notice says chats and uploads can be reviewed by people and used to improve Google products. So we upload only the placeholder pack art and renders in refs/, nothing confidential, no photos of real people, no prices or plans.",
 "Outputs are internal concept imagery only. Before anything is public or in an ad, the gate in the 2026-12-07 decision applies: no AI people shown as customers, drink colour matched to a real sample, AI labels as Meta, ASCI and Indian rules require.",
 "Expect small text on the pack to come out wrong (\"electrolyte mix\", \"3 flavours, 20 sticks\", sometimes the flavour names). That is fine. Judge the picture: light, hands, place, pack shape and colour order. We re-apply the exact pack art on our side (label lock) where the pack face is flat to the camera.",
 "AI people are invented people. If a face looks like someone real or famous, reject it.",
 "If the app refuses a prompt, remove the sentence about the person and try again, then tell us.",
]
GLOBAL_REJECT = "Always reject: sportswear, gym kit or exercise scenes; sweat; medical or clinical settings; other brands' logos or packs; powder or fruit splashes; condensation on the box or sachets; more than three props; pack colour blocks out of order (yellow nimbu, orange, green aam panna)."

md = [f"# {INTRO['title']}", "", INTRO['status'], "",
      "**What you do:** 2 to 3 short sessions in the free Gemini app and Google Flow, 12 stills and 3 to 4 short clips. **What we do:** pick, label-lock the pack, grade and build the concept page.", "",
      "Open `kit.html` in a browser for big thumbnails and copy buttons. This file has the same content.", "",
      "## Before you start (once)", ""] + [f"- {s}" for s in SETUP] + ["", "## How to run one shot", ""] + \
     [f"{i}. {s}" for i, s in enumerate(HOWTO, 1)] + ["", "## Day plan", ""] + [f"- **{d}:** {t}" for d, t in DAYS] + \
     ["", "## Shots in priority order", "", "| # | Shot | Tool | Ratio | Tries | Where it goes |", "|---|---|---|---|---|---|"] + \
     [f"| {s['id']} | {s['name']} | {s['tool']} | {s['ratio']} | {s['variants']} | {s['use']} |" for s in SHOTS] + ["", GLOBAL_REJECT, ""]
for s in SHOTS:
    md += [f"### {s['id']}. {s['name']}", "",
           f"- **Tool:** {s['tool']}. **Ratio:** {s['ratio']}. **Tries:** {s['variants']}.",
           "- **Attach:** " + ", ".join(f"`refs/{r}`" for r in refs_for(s['id'])), "",
           "**Prompt**", "", "```text", full(s), "```", ""]
    for i, e in enumerate(s['edits'], 1):
        md += [f"**Follow-up {i}**", "", "```text", e, "```", ""]
    md += [f"**Reject if:** {s['reject']}", ""]
md += ["## Videos in Flow (Veo), only from stills we approved", "",
       "In Flow choose image-to-video (frames to video), add the approved still as the first frame, pick the fast Veo option if offered, 16:9 or the still's ratio. Check the credit cost first. One or two tries each. **Reject if** the pack turns, bends, changes colour or grows new text, extra hands appear, or the camera swings.", ""]
for v in VIDEOS:
    md += [f"### {v['id']}. {v['name']} (from {v['src']})", "", "```text", v['prompt'], "```", ""]
md += ["## Hand back", ""] + [f"- {s}" for s in HANDBACK] + ["", "## Honest notes", ""] + [f"- {s}" for s in NOTES] + \
      ["", "## Studio side, after hand-back (Art Director and Developer)", "",
       "- Pull the Drive folder into `art/ai-imagery/founder-out/` (keep originals untouched) and log one row per file in `art/image-licence-log.csv` (kind `ai`, tool, date, \"internal concept only\").",
       "- Label lock: `art/ai-imagery/tests/label_lock.py` (usage notes at the top of the file). Works on pack faces that are flat and visible: carton fronts (S01, S04, S05, S07, S10, S12) and flat sachets (S03, S04, S08, S11). Sachets bent in hands (S02, S06, S09) get a check, not a lock; reject them if the word is wrong.",
       "- Then 100% check against the flat art, one grade across the set, internal label on every image.", ""]
open(os.path.join(KIT, 'KIT.md'), 'w').write("\n".join(md))

E = html.escape
def copyblock(label, text, k):
    return f'<div class="p"><div class="ph"><span>{E(label)}</span><button type="button" data-k="{k}">Copy</button></div><textarea id="{k}" readonly rows="9">{E(text)}</textarea></div>'
body = []
for s in SHOTS:
    thumbs = "".join(f'<figure><a href="refs/{E(r)}" download><img src="refs/{E(r)}" alt="Reference {E(r)}" loading="lazy"></a><figcaption>{E(r)}</figcaption></figure>' for r in refs_for(s['id']))
    blocks = copyblock('Prompt', full(s), s['id'] + 'p') + "".join(copyblock(f'Follow-up {i}', e, f"{s['id']}e{i}") for i, e in enumerate(s['edits'], 1))
    body.append(f'<section id="{s["id"]}"><h2><b>{s["id"]}</b> {E(s["name"])}</h2><p class="meta">{E(s["tool"])} &nbsp;|&nbsp; {E(s["ratio"])} &nbsp;|&nbsp; {s["variants"]} tries &nbsp;|&nbsp; {E(s["use"])}</p><div class="refs">{thumbs}</div>{blocks}<p class="rej"><b>Reject if:</b> {E(s["reject"])}</p></section>')
vids = "".join(f'<section id="{v["id"]}"><h2><b>{v["id"]}</b> {E(v["name"])} <small>from {v["src"]}</small></h2>{copyblock("Video prompt", v["prompt"], v["id"])}</section>' for v in VIDEOS)
nav = " ".join(f'<a href="#{s["id"]}">{s["id"]}</a>' for s in SHOTS) + " " + " ".join(f'<a href="#{v["id"]}">{v["id"]}</a>' for v in VIDEOS)
li = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(INTRO['title'])}</title>
<style>
body{{margin:0;font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;color:#1b1f1c;background:#f7f5f0}}
header,main{{max-width:1240px;margin:0 auto;padding:24px 32px}}
h1{{font-size:34px;line-height:1.1;margin:0 0 8px}} h2{{font-size:24px;margin:0 0 4px}} h2 b{{color:#b5461a;margin-right:8px}}
.meta{{color:#555;margin:0 0 16px}} nav{{position:sticky;top:0;background:#1b1f1c;padding:10px 32px;z-index:2}} nav a{{color:#fff;margin-right:14px;text-decoration:none;font-weight:600}}
section{{background:#fff;border:1px solid #e2ddd2;border-radius:6px;padding:24px;margin:24px 0}}
.refs{{display:flex;gap:16px;flex-wrap:wrap;margin-bottom:16px}} figure{{margin:0;width:280px}} figure img{{width:280px;height:330px;object-fit:contain;background:#eee;border-radius:4px;display:block}}
figcaption{{font-size:12px;color:#555;word-break:break-all}}
.p{{margin:10px 0}} .ph{{display:flex;justify-content:space-between;align-items:center;font-weight:600}}
textarea{{width:100%;box-sizing:border-box;font:15px/1.45 system-ui,sans-serif;padding:10px;border:1px solid #ccc;border-radius:4px;resize:vertical;background:#fbfaf7}}
button{{font:600 15px system-ui,sans-serif;padding:8px 18px;border:0;border-radius:4px;background:#1b1f1c;color:#fff;cursor:pointer}} button.ok{{background:#2d7a3a}}
.rej{{background:#fbefe9;padding:10px;border-radius:4px}} .box{{background:#fff;border:1px solid #e2ddd2;border-radius:6px;padding:16px 24px;margin:16px 0}}
</style></head><body>
<header><h1>{E(INTRO['title'])}</h1><p>{E(INTRO['status'])}</p>
<div class="box"><h3>Before you start</h3><ul>{li(SETUP)}</ul><h3>Each shot</h3><ol>{li(HOWTO)}</ol>
<h3>Day plan</h3><ul>{"".join(f"<li><b>{E(d)}:</b> {E(t)}</li>" for d,t in DAYS)}</ul><p class="rej">{E(GLOBAL_REJECT)}</p></div></header>
<nav>{nav}</nav><main>{"".join(body)}
<h2 style="margin-top:40px">Videos in Flow (Veo), from approved stills only</h2><p>Image-to-video with the approved still as first frame; fast Veo option if offered; check credit cost first; 1 to 2 tries. Reject if the pack turns, bends, changes colour or grows text, extra hands appear, or the camera swings.</p>{vids}
<div class="box"><h3>Hand back</h3><ul>{li(HANDBACK)}</ul><h3>Honest notes</h3><ul>{li(NOTES)}</ul></div></main>
<script>
document.querySelectorAll('button[data-k]').forEach(function(b){{b.addEventListener('click',function(){{
 var t=document.getElementById(b.dataset.k);t.select();
 var done=function(){{b.textContent='Copied';b.className='ok';setTimeout(function(){{b.textContent='Copy';b.className='';}},1500);}};
 if(navigator.clipboard&&window.isSecureContext){{navigator.clipboard.writeText(t.value).then(done,function(){{document.execCommand('copy');done();}});}}else{{document.execCommand('copy');done();}}
}});}});
</script></body></html>"""
open(os.path.join(KIT, 'kit.html'), 'w').write(page)
print('built', len(SHOTS), 'shots', len(VIDEOS), 'videos')
