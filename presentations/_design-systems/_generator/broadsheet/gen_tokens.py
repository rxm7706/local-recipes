import json, sys
S=sys.argv[1]
def c(name,val,usage): return {"name":name,"value":val,"usage":usage}

color=[
 c("color-bg","#f3f2f2","The page ground — paper. Set on body; every page, the cover and the print treatments sit on it. Text on it is color-text; accent and accent-2 are tuned to at least 3:1 against it (icons, large text, chrome), so paragraph-size accent text takes color-accent-700."),
 c("color-surface","#eae9e9","Fill of the one boxed component family: .card, .dialog and .input. Text on it is color-text."),
 c("color-text","#201e1d","Near-black ink for all text, on color-bg, color-surface and the pale ramp steps. Also the K plate of the print treatments."),
 c("color-accent","#0088b0","Cyan, the system's interactive color: primary button fill, links, focus ring, selection, checked controls, card kickers. The C plate of the print treatments. At 3:1 against color-bg — chrome, icons and large text, not body copy (use color-accent-700 for paragraph-size text). Text on an accent fill is color-bg."),
 c("color-accent-2","#d6006c","Magenta, the rarer second spot color. The M plate of the print treatments. Never in the same small component as color-accent."),
 c("color-divider","rgba(32, 30, 29, 0.16)","Hairlines and control borders: color-text at 16% (the source writes it as a 16% mix of color-text with transparent). Used by .input, .seg, .radio .dot, .btn-secondary and .table th; sections themselves are separated by whitespace, not by this."),
]
def ramp(role, vals, base_usage):
    out=[]
    for i,v in enumerate(vals):
        step=(i+1)*100
        if step<=300: u="Tinted fills, hovers and subtle borders."
        elif step==500: u="The role's base step."
        elif step>=700: u="Text on tinted fills and pressed states."
        else: u="Mid step between the tints and the deep steps."
        out.append((f"color-{role}-{step}",v,u))
    return out
neutral=["#f8f4f4","#eae7e7","#d7d3d3","#bab6b6","#9b9797","#7d7979","#605d5d","#444141","#2d2b2b"]
acc=["#e9f8ff","#cbeeff","#99e0ff","#62c5ee","#38a6cf","#1186ac","#006786","#004961","#0a303e"]
acc2=["#fff1f4","#ffdee6","#ffc0d0","#ff90b1","#ff458e","#d82071","#aa0b56","#790e3d","#4b1528"]
def rampTokens(role, vals, specific):
    toks=[]
    for i,v in enumerate(vals):
        step=(i+1)*100
        u=specific.get(step)
        if not u:
            if step<=300: u="Light step — tinted fills, hovers and subtle borders."
            elif step==500: u="The role's base step."
            elif step in (600,): u="Hover and pressed states — one step past the base."
            elif step>=700: u="Dark step — text on tinted fills and pressed states."
            else: u="Mid step of the ramp."
        toks.append(c(f"color-{role}-{step}",v,u))
    return toks
color+=rampTokens("neutral",neutral,{100:"Light step — .tag-neutral fill; tinted fills and subtle borders.",800:"Dark step — .tag-neutral text on color-neutral-100.",900:"Darkest step — the .dialog-backdrop scrim (at 50%) and the ink of the elevation shadows."})
color+=rampTokens("accent",acc,{100:"Light step — .tag-accent fill; tinted fills and subtle borders.",500:"The accent ramp's base step.",600:"Hover state of .btn-primary (one step past the base on a light ground).",700:"Pressed state of .btn-primary; the deep step for paragraph-size accent text on color-bg.",800:"Dark step — .tag-accent text on color-accent-100."})
color+=rampTokens("accent-2",acc2,{100:"Light step — .tag-accent-2 fill; tinted fills and subtle borders.",500:"The accent-2 ramp's base step.",800:"Dark step — .tag-accent-2 text on color-accent-2-100."})
color.append(c("color-process-yellow","#edbb00","The third process ink, muted to the same press-ink register as cyan and magenta: it completes the four-color set for the print treatments (the CMYK separation, the plate numerals and headlines). A print-treatment color, not an interface accent — body copy and chrome never take it."))
color.append(c("cmyk-num-ground","{color-bg}","The ground painted behind a .cmyk-num plate numeral so its multiply plates always have a backdrop; defaults to color-bg and can be overridden per slide on the .cmyk-num element."))
for t in color:
    pass

spacing=[
 c("space-1","5px","Smallest step: the offset under a figcaption and the side padding of a ghost button."),
 c("space-2","10px","Inside controls: vertical padding of .btn, table-cell padding, the gap inside a card and between buttons, the bottom margin of a heading."),
 c("space-3","15px","Card padding, paragraph spacing and the dialog's inner gap; the side padding of .btn is this step times 1.2."),
 c("space-4","20px","Nav and dialog padding, and the gap between nav items."),
 c("space-6","30px","Between groups of content — whitespace in place of a divider."),
 c("space-8","40px","The widest step — between sections; separate sections with whitespace, not rules."),
]
radius=[
 c("radius-sm","1px","The smallest step: swatches and small boxes."),
 c("radius-md","2px","Buttons, inputs, cards, the segmented control; tags take 0.75 of it."),
 c("radius-lg","4px","The dialog surface — the one component that rounds a little further."),
]
shadow=[
 c("shadow-sm","0 1px 2px rgba(45, 43, 43, 0.14)","Quiet lift — list rows, inputs (.elev-sm). Ink-tinted (color-neutral-900 at 14%) to suit the light ground."),
 c("shadow-md","0 3px 10px rgba(45, 43, 43, 0.16)","Cards and popovers (.elev-md). color-neutral-900 at 16%."),
 c("shadow-lg","0 12px 32px rgba(45, 43, 43, 0.22)","Dialogs float above everything (.elev-lg, .dialog). color-neutral-900 at 22%."),
]
fontWeight=[c("font-heading-weight","600","Weight of every heading and of the heading-face UI text (.btn, .card-title, .nav-brand, .dialog-title). Body copy stays at 400.")]

SAMPLE_H="A design system in Source Serif 4"
def st(name,size,lh,wt,usage,sample,ls=None,style=None,family=None):
    d={"name":name,"fontSize":size,"lineHeight":lh,"fontWeight":wt}
    if ls: d["letterSpacing"]=ls
    if style: d["fontStyle"]=style
    if family: d["family"]=family
    d["sample"]=sample; d["usage"]=usage
    return d
HLS="-0.015em"
groups=[
 {"name":"Headings","family":"heading","note":"Source Serif 4 at the heading weight (600), tight at 1.12 leading and -0.015em tracking. A fixed scale: density moves spacing, not sizes.","styles":[
   st("h1","42px",1.12,600,"Page title — one per page.",SAMPLE_H,HLS),
   st("h2","32px",1.12,600,"Section heading.",SAMPLE_H,HLS),
   st("h3","25px",1.12,600,"Subsection heading.",SAMPLE_H,HLS),
   st("h4","20px",1.12,600,"Minor heading.",SAMPLE_H,HLS),
   st("h5","16px",1.12,600,"Small heading.",SAMPLE_H,HLS),
   st("h6","13px",1.12,600,"Overline heading — set uppercase with 0.08em tracking.",SAMPLE_H,"0.08em"),
 ]},
 {"name":"Body","family":"body","note":"Source Serif 4 at 400, 1.55 leading. The true italic is loaded at the body weight: pull quotes and emphasis take it, never a synthesized oblique.","styles":[
   st("p-1","17px",1.55,400,"Lead paragraph.","Design tokens describe a look once and let every page inherit it."),
   st("p-2","15px",1.55,400,"Body copy at the reading size — the base type of body.","The quick brown fox jumps over the lazy dog — body copy at the reading size, where the pairing either sings or doesn't."),
   st("p-3","13px",1.55,400,"Captions, metadata and footnotes, one notch quieter than the body (color-text at 55%, the .text-muted class).","Captions, metadata and footnotes live down here, one notch quieter than the body."),
   st("caption","11px",1.55,400,"figcaption (color-text at 55%) and the card meta row (50%).","Fig. 1 — a photograph printed as its process plates."),
   st("italic","15px",1.55,400,"Pull quotes and emphasis — the serif's true italic voice, never a synthesized oblique. Size follows the text it sits in; 15px is the base.","Pull quotes and emphasis take the italic.",style="italic"),
 ]},
 {"name":"Interface","family":"body","note":"Type inside the components — all serif; there is no sans-serif for chrome.","styles":[
   st("button","14px",1.2,600,"Button label (.btn), set in the heading face at the heading weight; matches the .input's 14px.","Continue",family="heading"),
   st("field-label","12px",1.55,400,"Label above a field (.field > label), color-text at 70%.","Project name"),
   st("input","14px",1.55,400,"Text inside .input and .radio, table cells and nav links.","Untitled project"),
   st("kicker","10px",1.55,400,"Card kicker — uppercase, 0.1em tracking, in color-accent.","Getting started",ls="0.1em"),
   st("card-title","17px",1.2,600,"Card title (.card-title), heading face.","Pick a direction",family="heading"),
   st("card-body","13px",1.55,400,"Card body copy (.card-body), at 80% opacity.","Three variants of the current theme, one axis at a time."),
   st("nav-brand","18px",1.55,600,"Header brand (.nav-brand), heading face.","Broadsheet",family="heading"),
   st("dialog-title","20px",1.55,600,"Dialog title (.dialog-title), heading face.","Publish this page?",family="heading"),
   st("table-head","11px",1.55,400,"Table header cells (.table th) — uppercase, 0.08em tracking, color-text at 60%.","Status",ls="0.08em"),
 ]},
]
tokens={
 "name":"Broadsheet","version":1,
 "color":{"note":"One light theme — this system shows no dark surfaces. Three tonal ramps (100 light to 900 dark) generated in OKLCH on a shared lightness scale, so the same step of any ramp has the same visual weight; prefer a ramp step over an ad-hoc color-mix().","themes":[{"id":"light","name":"Light"}],"tokens":color},
 "type":{"fonts":[],"families":{"heading":"\"Source Serif 4\", system-ui, sans-serif","body":"\"Source Serif 4\", system-ui, sans-serif"},"groups":groups},
 "spacing":{"note":"4px base at 1.25× density, baked into the scale — use the variables, not raw numbers. No 5, 7 step: the scale skips from space-4 to space-6.","tokens":spacing},
 "radius":{"note":"2px base — a hair of softening, never a pill.","tokens":radius},
 "shadow":{"note":"Elevation derived from the ground: soft ink-tinted shadows (color-neutral-900) on the light ground.","tokens":shadow},
 "fontWeight":{"tokens":fontWeight},
}
# fix: spacing note - remove invented sentence
tokens["spacing"]["note"]="4px base at 1.25× density, baked into the scale — use the variables, not raw numbers. The scale skips from space-4 to space-6."
json.dump(tokens,open(S+"/tokens.json","w"),indent=2,ensure_ascii=False)
print(len(color),len(spacing),len(radius),len(shadow))
print(sum(len(g['styles']) for g in groups))
