#!/usr/bin/env python3
"""Build separate draft Agent Plugins ZIPs from the existing 39 local skills.

Not a publisher. The output requires review, developer verification and
any missing listing assets before public submission.
"""
import argparse, json, re, shutil, struct, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--publisher", required=True, help="Name of intended verified developer identity")
p.add_argument("--out", type=Path, default=ROOT/"dist"/"chatgpt")
p.add_argument("--icons", type=Path, help="Directory of approved square PNGs, named <skill>.png")
p.add_argument("--listing", type=Path, help="Optional JSON with verified HTTPS listing URLs")
a=p.parse_args()
publisher=a.publisher.strip()
if not 1<=len(publisher)<=80: p.error("Publisher must be 1–80 characters")
skills=sorted(x for x in (ROOT/"skills").iterdir() if x.is_dir())
if len(skills)!=39: raise SystemExit(f"Expected 39 skills, found {len(skills)}")
catalog={
"omnis":("Creative project workflows","Creativity","Plan a cinematic short film with Omnis."),
"switchboard":("Intelligent skill routing","Productivity","Recommend a workflow for a cinematic personal film."),
"atelier":("Premium web interfaces","Creativity","Build a polished responsive dashboard."),
"sentient":("AI agent workflows","Developer Tools","Design an assistant with visible tool approvals."),
"montage":("Cinematic motion production","Creativity","Create a cinematic product trailer."),
"forge":("Games and interactive worlds","Entertainment","Prototype a playable 3D puzzle game."),
"sprite":("Animated companions","Creativity","Build an animated desktop companion."),
"craft":("Plugins and MCP workflows","Developer Tools","Design a reusable skills-only plugin."),
"kinetic":("Physics-driven motion","Creativity","Create a spring-driven animated dock."),
"nexus":("Agent interfaces","Developer Tools","Design an agent execution timeline."),
"flux":("Fluid UI animation","Creativity","Implement an accessible animated layout."),
"choreo":("DOM and SVG animation","Creativity","Animate a sequence of SVG elements."),
"glyph":("Vector animation playback","Creativity","Integrate a Lottie animation."),
"glide":("Smooth interpolation","Developer Tools","Interpolate a changing numeric value."),
"tween":("Object-property animation","Creativity","Animate an object along a timeline."),
"pulse":("Animated live counters","Creativity","Design a live telemetry counter."),
"forma":("Design system workflows","Creativity","Plan a reusable interface design system."),
"loom":("Motion design principles","Creativity","Improve the timing of interface transitions."),
"tempo":("Timeline choreography","Creativity","Design a synchronized animation sequence."),
"frame":("Frame-accurate video","Creativity","Compose a short captioned video."),
"axiom":("Mathematical animation","Education & Research","Animate a geometric proof."),
"storyboard":("Animated explainers","Education & Research","Create an animated technical explainer."),
"loop":("Animated GIF workflows","Creativity","Export a short animation as a GIF."),
"iris":("Visual asset direction","Creativity","Develop a cohesive set of original visual assets."),
"hyper":("HTML motion graphics","Creativity","Build a deterministic HTML motion composition."),
"cinema":("Cinematic video workflows","Creativity","Plan and produce a cinematic sequence."),
"sketch":("Canvas editor workflows","Developer Tools","Prototype a draggable canvas editor."),
"vector":("2D graphics workflows","Creativity","Create an animated vector graphic."),
"prism":("Spatial web graphics","Creativity","Design an interactive spatial scene."),
"hatch":("Animated character sprites","Creativity","Design a consistent mascot sprite sheet."),
"arcade":("Playable game prototypes","Entertainment","Prototype a game with clear controls."),
"sculpt":("3D asset workflows","Creativity","Plan a pipeline for original 3D assets."),
"orbit":("Interactive 3D scenes","Creativity","Design a 3D product viewer."),
"vox":("Narration workflows","Creativity","Prepare natural cinematic narration."),
"resonance":("Voice interface design","Developer Tools","Design a speech preview interface."),
"echo":("Transcription workflows","Productivity","Prepare timestamped subtitles for an audio file."),
"pilot":("Software engineering","Developer Tools","Implement and test a small software feature."),
"foundry":("Plugin packaging","Developer Tools","Validate a reusable skill package."),
"bridge":("Interactive MCP apps","Developer Tools","Plan an interactive MCP application."),
}
if set(catalog)!=set(x.name for x in skills): raise SystemExit("Catalog mismatch")
listing=json.loads(a.listing.read_text(encoding="utf-8")) if a.listing else {}
allowed_urls={"websiteURL","supportURL","privacyPolicyURL","termsOfServiceURL"}
if not isinstance(listing,dict) or set(listing)-allowed_urls: raise SystemExit("Invalid listing fields")
for key,value in listing.items():
    if not isinstance(value,str) or not value.startswith("https://") or len(value)>1024:
        raise SystemExit(f"Invalid URL: {key}")
a.out.mkdir(parents=True,exist_ok=True)
report=[]
for folder in skills:
    name=folder.name
    subtitle,category,prompt=catalog[name]
    assert len(subtitle)<=30 and len(prompt)<=128
    files={}
    for file in sorted(folder.rglob("*")):
        if file.is_symlink(): raise SystemExit(f"Symlink rejected: {file}")
        if file.is_file():
            files["skills/"+name+"/"+file.relative_to(folder).as_posix()]=file.read_bytes()
    key=f"skills/{name}/SKILL.md"
    body=files[key].decode("utf-8")
    if not re.search(r"^name:\s*"+re.escape(name)+r"\s*$",body,re.M): raise SystemExit(f"Bad frontmatter: {name}")
    if name=="switchboard":
        # Public Work users must not be directed to private account inventories.
        body=body.replace("Discover user skills in", "In ChatGPT Work, discover the skills actually available in the current session using the host's supported skill discovery. Treat the bundled catalog as an index, not proof of installation. In Codex, discover user skills in")
        body=body.replace("For Codex, build a local composite", "In ChatGPT Work, compose a new portable skill package when genuinely needed and save it as an artifact if the host supports file creation. Do not claim it was installed, registered, or published. If authorized private plugin creation is available, follow its documented workflow and verify the result. For Codex, build a local composite")
        files[key]=body.encode("utf-8")
    display=name.capitalize()
    description=f"{subtitle}. Reusable instructions and supporting references for {prompt.rstrip('.').lower()}. Uses available host tools and project dependencies; external services and runtimes are not included."
    interface={"displayName":display,"shortDescription":subtitle,"longDescription":description,"developerName":publisher,"category":category,"defaultPrompt":prompt,**listing}
    gaps=[]
    icon=a.icons/(name+".png") if a.icons else None
    if icon and icon.is_file():
        data=icon.read_bytes()
        if len(data)<24 or data[:8]!=b"\x89PNG\r\n\x1a\n" or data[12:16]!=b"IHDR" or len(data)>5*1024*1024:
            raise SystemExit(f"Bad icon: {icon}")
        width,height=struct.unpack(">II",data[16:24])
        if width!=height or not 256<=width<=4096: raise SystemExit(f"Icon must be square 256–4096px: {icon}")
        files["assets/icon.png"]=data
        interface.update(logo="assets/icon.png",composerIcon="assets/icon.png")
    else: gaps.append("Approved listing/composer icon missing")
    manifest={"$schema":"https://agent-plugins.org/schemas/1.0.0/plugin.schema.json","name":name,"version":"1.0.0","description":description,"author":{"name":publisher},"extensions":{"com.openai":{"interface":interface,"review":{"prompts":[prompt]},"publication":{"release_notes":"Initial public skills-only release."}}}}
    files["plugin.json"]=(json.dumps(manifest,indent=2)+"\n").encode("utf-8")
    for path,data in files.items():
        if path.endswith((".md",".yaml",".json",".js")):
            if re.search(rb"(?:plugins_|splugrel_)[a-f0-9]{32}|federiconassi15@gmail\.com",data,re.I):
                raise SystemExit(f"Private account metadata found: {path}")
    out=a.out/(name+".zip")
    with zipfile.ZipFile(out,"w",compression=zipfile.ZIP_DEFLATED) as z:
        for path,data in files.items(): z.writestr(path,data)
    with zipfile.ZipFile(out) as z:
        if z.testzip() is not None or set(z.namelist())!=set(files): raise SystemExit(f"Bad ZIP: {out}")
        json.loads(z.read("plugin.json"))
    report.append({"name":name,"archive":out.name,"status":"DRAFT — not submitted","missing":gaps+["Developer verification, rights and listing review, policy attestations, country/commerce decisions and portal checks pending"]})
(a.out/"submission-report.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(f"Built {len(report)} draft archives in {a.out}. Review submission-report.json. No publication performed.")
