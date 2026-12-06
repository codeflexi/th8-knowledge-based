"""Build biotech / biopharma capability map L1–L4 (discovery to GMP manufacturing and market) page + CSV + JSON from bio_caps.txt."""
import csv, html, json, sys, pathlib

src = pathlib.Path(sys.argv[1]).read_text().splitlines()
out = pathlib.Path(sys.argv[2])
SURF = 'MLFSOPA'
SYS = ['SAP', 'ELN', 'LIMS', 'MES', 'QMS', 'CTMS', 'RIM', 'FC']
rows = []
for ln in src:
    if not ln.strip() or ln.startswith('#'):
        continue
    p = [x.strip() for x in ln.split('|')] + ['', '', '']
    cid = p[0]
    lvl = 1 if len(cid) == 1 else 2 if '.' not in cid else cid.count('.') + 2
    sy = [s for s in p[5].split(',') if s]
    assert all(s in SYS for s in sy), (cid, sy)
    assert all(c in SURF for c in p[3]), (cid, p[3])
    rows.append(dict(id=cid, level=lvl, en=p[1], th=p[2], build=p[3], core=p[4], sys=sy))
by = {r['id']: r for r in rows}
assert len(by) == len(rows)

def parent(r):
    return '' if r['level'] == 1 else (r['id'][0] if r['level'] == 2 else r['id'].rsplit('.', 1)[0])

kids = {}
for r in rows:
    if r['level'] > 1:
        kids.setdefault(parent(r), []).append(r)
for r in rows:
    if r['level'] == 4:
        r['build'] = by[parent(r)]['build']
    if r['level'] >= 3:
        l2 = by[r['id'].split('.')[0]]
        r['core'], r['sys'] = l2['core'], l2['sys']

base = 'biotech-capability-map-l1-l4'
with open(out / f'{base}.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['ID', 'Level', 'Parent', 'Capability (EN)', 'ความสามารถ (TH)', 'Patient / HCP app', 'Lab bench', 'GMP floor', 'Field (CRA, rep, MSL)', 'Partner API', 'Ops Web Portal', 'AI Agent',
                'SAP S/4HANA', 'ELN', 'LIMS', 'MES / eBR', 'eQMS', 'CTMS / EDC', 'RIM / Safety', 'Prediction', 'Core / system of record', 'Status'])
    for r in rows:
        b = r['build']
        w.writerow([r['id'], f"L{r['level']}", parent(r), r['en'], r['th']] + ['Y' if k in b else '' for k in SURF]
                   + ['Y' if s in r['sys'] else '' for s in SYS] + [r['core'], 'ตัวอย่าง / draft'])
csv_text = (out / f'{base}.csv').read_text()
(out / f'{base}.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1))

counts = {l: sum(1 for r in rows if r['level'] == l) for l in (1, 2, 3, 4)}
l3 = [r for r in rows if r['level'] == 3]
l2s = [r for r in rows if r['level'] == 2]
e = html.escape
COL = dict(A='#2b5fb4', B='#0e8a8a', C='#d2471f', D='#7a52c4', E='#1f7a3f', F='#8a5a1c', G='#5a6b2a', H='#b3261e', I='#6b5a8a', J='#4a5a73')
TAG = dict(M=('smartphone', 'Patient · HCP app'), L=('biotech', 'Lab bench · instruments, tablet'), F=('precision_manufacturing', 'GMP floor · eBR, HMI'), S=('phone_android', 'Field · CRA, rep, MSL'), O=('api', 'Partner API · CRO, CDMO, regulator'), P=('desktop_windows', 'Ops Portal'), A=('smart_toy', 'AI Agent'))
SYSN = dict(SAP=('database', 'SAP S/4HANA'), ELN=('edit_note', 'ELN'), LIMS=('science', 'LIMS'), MES=('factory', 'MES / eBR'), QMS=('verified', 'eQMS'), CTMS=('clinical_notes', 'CTMS / EDC'), RIM=('gavel', 'RIM / Safety'), FC=('insights', 'Prediction'))

def bi(r, cls=''):
    return f'<span class="bi {cls}"><span class="en">{e(r["en"])}</span><span class="th">{e(r["th"])}</span></span>'

def tags(b):
    return ''.join(f'<span class="tg t{k}" title="{TAG[k][1]}"><span class="ms" aria-hidden="true">{TAG[k][0]}</span>{k}</span>' for k in SURF if k in b)

def stags(sy):
    return ''.join(f'<span class="sy y{s}" title="{SYSN[s][1]}">{SYSN[s][1] if s != "SAP" else "SAP"}</span>' for s in SYS if s in sy)

def ds(r):
    return e(' '.join([r['id'], r['en'], r['th']] + r['sys']).lower())

def tok(b, sy):
    return ' ' + ' '.join(list(b) + sy) + ' '

doms = []
for d in [r for r in rows if r['level'] == 1]:
    cards = []
    for c2 in kids[d['id']]:
        l3s = []
        for c3 in kids.get(c2['id'], []):
            l4 = ''.join(f'<li data-s="{ds(c4)}"><span class="id">{c4["id"]}</span>{bi(c4)}</li>' for c4 in kids.get(c3['id'], []))
            l3s.append(f'<div class="l3" data-s="{ds(c3)}" data-b="{tok(c3["build"], c3["sys"])}"><p><span class="id">{c3["id"]}</span>{bi(c3,"b3")}<span class="tgs">{tags(c3["build"])}</span></p><ul>{l4}</ul></div>')
        allb = ''.join(k for k in SURF if any(k in x['build'] for x in kids.get(c2['id'], [])))
        core = f'<span class="core"><span class="ms" aria-hidden="true">hub</span>{e(c2["core"])}</span>' if c2['core'] else ''
        cards.append(f'''<details class="l2" data-s="{ds(c2)}" data-b="{tok(allb, c2["sys"])}"><summary><span class="id">{c2["id"]}</span>{bi(c2,"b2")}<span class="meta">{tags(allb)}{stags(c2["sys"])}<span class="cnt">{len(kids.get(c2["id"], []))} L3</span></span></summary><div class="body">{core}{''.join(l3s)}</div></details>''')
    doms.append(f'''<section class="dom" style="--k:{COL[d["id"]]}"><header class="dh"><span class="dl">{d["id"]}</span>{bi(d,"b1")}</header><div class="cards">{''.join(cards)}</div></section>''')

surf_rows = ''.join(f'<tr><td><span class="tg t{k}"><span class="ms" aria-hidden="true">{TAG[k][0]}</span>{k}</span> {TAG[k][1]}</td><td class="num">{sum(1 for r in l3 if k in r["build"])}</td><td class="ids">{", ".join(r["id"] for r in l3 if k in r["build"])}</td></tr>' for k in SURF)
SYSDESC = dict(
    SAP='ERP และ system of record: วัสดุ batch ลูกค้า ผู้ขาย ต้นทุนโครงการ (PS) การผลิตแบบ process (PP-PI) คุณภาพ (QM) สต็อก บัญชี (S/4HANA คือ ERP ที่รันบนฐานข้อมูล HANA)',
    ELN='สมุดบันทึกการทดลองอิเล็กทรอนิกส์: โปรโตคอล ผลการทดลอง การพัฒนากระบวนการ',
    LIMS='ระบบห้องแล็บ: ตัวอย่าง ผลทดสอบ ความคงตัว ข้อมูลเครื่องมือ ผล QC ที่ใช้ปล่อย batch',
    MES='หน้าไลน์ GMP: บันทึก batch อิเล็กทรอนิกส์ (eBR) ตรวจเฉพาะรายการผิดปกติ ต่อ SAP PP-PI',
    QMS='ระบบคุณภาพ: deviation CAPA change control SOP การอบรม audit การรับรองระบบและเครื่องมือ',
    CTMS='งานคลินิก: แผนและสถานะการศึกษา สถานวิจัย EDC/eCRF IRT eTMF',
    RIM='ทะเบียนยาและความปลอดภัย: แฟ้ม eCTD สถานะทะเบียน รายงานอาการไม่พึงประสงค์ และข้อมูลการแพทย์',
    FC='พยากรณ์การรับอาสาสมัคร ยาทดลอง ความต้องการเชิงพาณิชย์ อายุยา เครื่องเสีย และ AI ช่วยออกแบบโมเลกุล')
sys_rows = ''.join(f'<tr><td><span class="sy y{s}">{SYSN[s][1]}</span></td><td>{SYSDESC[s]}</td><td class="num">{sum(1 for r in l2s if s in r["sys"])}</td><td class="ids">{", ".join(r["id"] for r in l2s if s in r["sys"])}</td></tr>' for s in SYS)

page = f'''<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Biotech Capability Map</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Google+Sans:wght@400;500;700&family=Prompt:wght@300;400;500;600&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,400,0,0&display=block">
<style>
/* Same sheet as the bank, trading, retail and F&B maps: wall of L2 cards per domain, surface tags per L3, system chips per L2 (SAP, ELN, LIMS, MES, eQMS, CTMS, RIM, Prediction) */
:root{{color-scheme:light dark;--bg:light-dark(#f3f5f8,#0f141c);--paper:light-dark(#fff,#171e2a);--ink:light-dark(#152033,#e8edf5);--muted:light-dark(#5b677b,#9aa7bb);--rule:light-dark(#dbe1ea,#2a3445);--soft:light-dark(#f7f9fc,#1c2533);
 --tM:#2b5fb4;--tL:#0e8a8a;--tS:#d2471f;--tF:#5a6b2a;--tO:#1f7a3f;--tP:#a86a00;--tA:#7a52c4}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 'Google Sans','Prompt',system-ui,sans-serif;overflow-x:clip}}
.ms{{font-family:'Material Symbols Rounded';font-weight:normal;font-style:normal;font-size:20px;line-height:1;display:inline-block;white-space:nowrap;font-feature-settings:'liga';-webkit-font-smoothing:antialiased;vertical-align:-4px}}
.wrap{{max-width:1320px;margin:0 auto;padding:clamp(20px,3vw,40px) max(16px,3vw)}}
h1{{margin:0;font-size:clamp(28px,4vw,44px);line-height:1.08;text-wrap:balance}}
h1 small{{display:block;font-size:.5em;color:var(--muted);font-weight:500;margin-top:6px}}
h2{{font-size:22px;margin:0 0 8px}}
.lead{{max-width:900px;color:var(--muted);font-size:16px;margin:12px 0 0}}
.ladder{{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 6px}}
.ladder span{{border:1px solid var(--rule);background:var(--paper);border-radius:8px;padding:6px 12px;font-size:14px}}
.note{{font-size:13px;color:var(--muted);margin:6px 0 0}}
.tag{{display:inline-block;font-size:12px;border:1px solid #c27a00;color:#a86a00;border-radius:999px;padding:1px 8px;margin-left:6px;vertical-align:2px}}
.ref{{margin-top:20px;background:var(--paper);border:1px solid var(--rule);border-radius:14px;padding:16px;display:grid;gap:8px}}
.lane{{display:grid;grid-template-columns:150px minmax(0,1fr);gap:12px;align-items:center}}
.lane>b{{font-size:13px;color:var(--muted);font-weight:500}}
.lane .its{{display:flex;flex-wrap:wrap;gap:8px}}
.it{{border:1px solid var(--rule);border-radius:10px;padding:6px 10px;font-size:14px;background:var(--soft);display:inline-flex;gap:6px;align-items:center}}
.it.k{{border:2px solid var(--c);background:var(--paper)}}.it.k .ms{{color:var(--c);flex:none}}
.lane.core-l .it{{border:2px solid #1d4e89;background:light-dark(#e8f0fb,#14243a)}}
.arrow{{text-align:center;color:var(--muted);line-height:1}}
.rule-box{{margin-top:6px;border-left:4px solid var(--tA);padding:8px 12px;background:var(--soft);font-size:14px;border-radius:0 8px 8px 0}}
.bar{{position:sticky;top:0;z-index:5;background:var(--bg);display:flex;gap:8px;flex-wrap:wrap;align-items:center;padding:14px 0;margin-top:18px;border-bottom:1px solid var(--rule)}}
.bar input{{flex:1 1 240px;font-size:16px;font-family:inherit;padding:10px 14px;border:1px solid var(--rule);border-radius:10px;background:var(--paper);color:var(--ink);min-height:44px}}
.bar button{{font:600 14px 'Google Sans','Prompt',sans-serif;min-height:44px;padding:0 12px;border-radius:10px;border:1px solid var(--rule);background:var(--paper);color:var(--ink);cursor:pointer;display:inline-flex;gap:6px;align-items:center}}
.bar button[aria-pressed=true]{{background:var(--ink);color:var(--paper);border-color:var(--ink)}}
.bar button:focus-visible,.bar input:focus-visible,summary:focus-visible{{outline:3px solid #2b5fb4;outline-offset:2px}}
.bar .sep{{width:1px;align-self:stretch;background:var(--rule)}}
#hits{{font-size:13px;color:var(--muted)}}#toast{{font-size:13px;color:#0e8a8a}}
.wall{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:18px;align-items:start}}
.dom{{background:var(--paper);border:1px solid var(--rule);border-top:6px solid var(--k);border-radius:12px;padding:12px}}
.dh{{display:flex;gap:10px;align-items:center;margin-bottom:10px}}
.dl{{width:34px;height:34px;border-radius:8px;background:var(--k);color:#fff;display:grid;place-items:center;font-weight:700;flex:none}}
.bi{{display:inline-flex;flex-direction:column;line-height:1.25}}
.bi .th{{font-size:.88em;color:var(--muted)}}
.b1 .en{{font-weight:700;font-size:17px}}
.cards{{display:grid;gap:8px}}
.l2{{border:1px solid var(--rule);border-radius:10px;background:var(--soft)}}
.l2[open]{{background:var(--paper);border-color:var(--k)}}
summary{{list-style:none;cursor:pointer;display:grid;grid-template-columns:auto 1fr;gap:4px 8px;padding:10px 12px;min-height:44px}}
summary::-webkit-details-marker{{display:none}}
.b2 .en{{font-weight:600}}
.id{{flex:none;font-size:12px;font-weight:700;color:var(--k);font-variant-numeric:tabular-nums;padding-top:2px;white-space:nowrap}}
.meta{{grid-column:2;display:flex;gap:4px;flex-wrap:wrap;align-items:center}}
.cnt{{font-size:11.5px;border-radius:999px;padding:1px 8px;border:1px solid var(--rule);color:var(--muted);white-space:nowrap}}
.tg{{flex:none;display:inline-flex;align-items:center;gap:2px;font-size:11px;font-weight:700;border-radius:6px;padding:1px 5px 1px 3px;color:#fff;white-space:nowrap}}
.tg .ms{{font-size:14px;vertical-align:0}}
.tM{{background:var(--tM)}}.tL{{background:var(--tL)}}.tF{{background:var(--tF)}}.tS{{background:var(--tS)}}.tO{{background:var(--tO)}}.tP{{background:var(--tP)}}.tA{{background:var(--tA)}}
.sy{{flex:none;font-size:10.5px;font-weight:700;border-radius:5px;padding:0 5px;border:1.5px solid var(--c);color:var(--c);white-space:nowrap;background:var(--paper)}}
.ySAP{{--c:light-dark(#1d4e89,#7fb0e8)}}.yELN{{--c:light-dark(#0b6e6e,#6fd0d0)}}.yLIMS{{--c:light-dark(#1f6f3a,#7fd39a)}}.yMES{{--c:light-dark(#4d5e1a,#b5c97a)}}.yQMS{{--c:light-dark(#a01e5a,#f08cbc)}}.yCTMS{{--c:light-dark(#b23c12,#f08c66)}}.yRIM{{--c:light-dark(#5a3e8a,#bfa6ec)}}.yWMS{{--c:light-dark(#7a4f12,#d9a55a)}}.yTMS{{--c:light-dark(#3d4b61,#a9b6cc)}}.yFC{{--c:light-dark(#7a2a8c,#d08be0)}}
.body{{padding:0 12px 10px;display:grid;gap:10px}}
.core{{font-size:12.5px;color:var(--muted);display:flex;gap:6px;align-items:flex-start;background:var(--soft);border-radius:8px;padding:6px 8px}}
.core .ms{{flex:none;font-size:16px;color:#1d4e89}}
.l3{{border-top:1px solid var(--rule);padding-top:8px}}
.l3 p{{margin:0;display:flex;gap:8px;flex-wrap:wrap}}
.l3 .tgs{{display:flex;gap:3px;flex-wrap:wrap;margin-left:auto}}
.b3 .en{{font-weight:600;font-size:14.5px}}
.l3 ul{{list-style:none;margin:6px 0 0;padding:0 0 0 14px;border-left:2px solid var(--rule);display:grid;gap:4px}}
.l3 li{{display:flex;gap:8px;font-size:13.5px}}
.l3 li .id{{color:var(--muted);font-weight:500;font-size:11.5px}}
.hide{{display:none!important}}
.panel{{margin-top:26px;background:var(--paper);border:1px solid var(--rule);border-radius:12px;padding:16px;overflow-x:auto}}
table{{border-collapse:collapse;width:100%;font-size:14px}}th,td{{text-align:left;padding:7px 8px;border-bottom:1px solid var(--rule);vertical-align:top}}th{{color:var(--muted);font-weight:500}}
td.num{{text-align:right;font-variant-numeric:tabular-nums}}td.ids{{font-size:12.5px;color:var(--muted)}}
.wide table{{min-width:760px}}
.ok{{color:#1f7a3f}}.part{{color:#a86a00}}.todo{{color:#b3261e}}
a{{color:inherit}}
.foot{{font-size:12.5px;color:var(--muted);margin-top:22px}}
@media(max-width:1200px){{.wall{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
@media(max-width:900px){{.wall{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:640px){{.wall{{grid-template-columns:minmax(0,1fr)}}.lane{{grid-template-columns:minmax(0,1fr);gap:4px}}.bar .sep{{display:none}}}}
</style></head><body><main class="wrap">
<h1>Biotech Capability Map L1–L4<small>แผนที่ความสามารถองค์กรเทคโนโลยีชีวภาพ (biopharma) L1–L4 จากวิจัยถึงตลาด <span class="tag">ตัวอย่าง · ร่างแรก</span></small></h1>
<p class="lead">ร่างของเราเองสำหรับบริษัท biotech ด้านยาชีววัตถุ วัคซีน หรือ biosimilar ในไทย ที่วิจัยเอง ทดลองทางคลินิกผ่าน CRO ผลิตเองในโรงงาน GMP หรือจ้าง CDMO แล้วขายให้โรงพยาบาลและรัฐ (ไม่ใช่ข้อมูลภายในของบริษัทใด) ทุก L3 มีป้ายว่าสร้างบนช่องทางไหน และทุก L2 มีป้ายระบบหลัก: <b>SAP S/4HANA</b>, <b>ELN</b>, <b>LIMS</b>, <b>MES / eBR</b>, <b>eQMS</b>, <b>CTMS / EDC</b>, <b>RIM / Safety</b> และ <b>Prediction</b> · Our own draft for a Thai biopharma company, tagged by build surface and core system.</p>
<div class="ladder"><span><b>L1</b> Domain · กลุ่มงาน · <b>{counts[1]}</b></span><span><b>L2</b> Capability · ความสามารถ · <b>{counts[2]}</b></span><span><b>L3</b> Sub-capability · ความสามารถย่อย · <b>{counts[3]}</b></span><span><b>L4</b> Activity-level · งานย่อย · <b>{counts[4]}</b></span></div>

<section class="ref" aria-label="Reference architecture">
 <h2>ภาพอ้างอิง: capability ไปสร้างที่ไหน · Where each capability gets built</h2>
 <div class="lane"><b>ช่องทาง · Surfaces</b><div class="its">{''.join(f'<span class="it k" style="--c:var(--t{k})"><span class="ms" aria-hidden="true">{TAG[k][0]}</span>{k} · {TAG[k][1]}</span>' for k in SURF)}</div></div>
 <div class="arrow ms" aria-hidden="true">south</div>
 <div class="lane"><b>ประตูเข้า · Access</b><div class="its"><span class="it">API gateway</span><span class="it">Partner exchange (CRO, CDMO, 3PL)</span><span class="it">Instrument integration</span><span class="it">Agent tools (MCP / API) + policy</span><span class="it">Electronic signatures (21 CFR Part 11 / Annex 11 style)</span></div></div>
 <div class="arrow ms" aria-hidden="true">south</div>
 <div class="lane"><b>วิจัยและคลินิก · R&amp;D &amp; clinical</b><div class="its"><span class="it"><span class="sy yELN">ELN</span> บันทึกการทดลอง</span><span class="it"><span class="sy yLIMS">LIMS</span> ห้องแล็บและ QC</span><span class="it"><span class="sy yCTMS">CTMS / EDC</span> การทดลองทางคลินิก</span><span class="it"><span class="sy yRIM">RIM / Safety</span> ทะเบียนยาและ PV</span><span class="it"><span class="sy yFC">Prediction</span> พยากรณ์และ AI</span></div></div>
 <div class="arrow ms" aria-hidden="true">south</div>
 <div class="lane"><b>การผลิตและคุณภาพ · GMP</b><div class="its"><span class="it"><span class="sy yMES">MES / eBR</span> หน้าไลน์</span><span class="it"><span class="sy yQMS">eQMS</span> deviation CAPA change</span><span class="it">SCADA · bioreactor · historian</span><span class="it">Environmental monitoring sensors</span></div></div>
 <div class="arrow ms" aria-hidden="true">south</div>
 <div class="lane core-l"><b>Core · SAP S/4HANA</b><div class="its"><span class="it">Master data: material, batch, site, vendor</span><span class="it">PS: R&amp;D project cost</span><span class="it">PP-PI: process order</span><span class="it">QM · batch status</span><span class="it">EWM: GxP storage</span><span class="it">SD · FI/CO</span></div></div>
 <p class="rule-box"><b>กติกาสำหรับ AI agent:</b> agent ค้นงานวิจัย ร่างเอกสาร สรุป deviation และชี้รายการผิดปกติใน batch record แล้ว <b>เสนอ</b> ให้คนตรวจ การปล่อย batch การลงนามอิเล็กทรอนิกส์ การยื่นทะเบียน และการรายงานความปลอดภัย ต้องทำโดยคนที่มีสิทธิ์ และโมเดลที่ใช้กับงาน GxP ต้อง validate ก่อน · Agents draft and flag; qualified people sign, release and submit.</p>
</section>

<div class="bar">
 <input id="q" type="search" placeholder="ค้นหา เช่น LIMS, eBR, CAPA, cold chain, eCTD, D3.2" aria-label="ค้นหา capability">
 {''.join(f'<button type="button" class="f" data-f="{k}" aria-pressed="false"><span class="ms" aria-hidden="true">{TAG[k][0]}</span>{k}</button>' for k in SURF)}
 <span class="sep"></span>
 {''.join(f'<button type="button" class="f" data-f="{s}" aria-pressed="false"><span class="ms" aria-hidden="true">{SYSN[s][0]}</span>{SYSN[s][1]}</button>' for s in SYS)}
 <button id="open" type="button"><span class="ms" aria-hidden="true">unfold_more</span>เปิดทั้งหมด</button>
 <button id="close" type="button"><span class="ms" aria-hidden="true">unfold_less</span>ปิด</button>
 <button id="copy" type="button"><span class="ms" aria-hidden="true">content_copy</span>คัดลอก CSV</button>
 <span id="hits"></span><span id="toast" role="status"></span>
</div>
<div class="wall" id="wall">{''.join(doms)}</div>

<section class="panel wide"><h2>ระบบหลักกับ capability · Core systems</h2>
<table><thead><tr><th>ระบบ</th><th>ทำหน้าที่</th><th class="num">L2</th><th>รหัส L2</th></tr></thead><tbody>{sys_rows}</tbody></table>
<p class="note">ป้ายระบบอยู่ที่ L2 และ L3/L4 ใช้ตาม L2 · ชื่อระบบเป็นประเภท ไม่ได้ระบุผู้ขาย และไม่ได้ยืนยันว่าบริษัทใดใช้ระบบใด</p></section>

<section class="panel wide"><h2>Build backlog ตามช่องทาง · L3 by surface</h2>
<table><thead><tr><th>ช่องทาง</th><th class="num">L3</th><th>รหัส L3</th></tr></thead><tbody>{surf_rows}</tbody></table></section>

<section class="panel wide"><h2>ตัวอย่างงานพยากรณ์และ AI ที่ต่อกัน · How prediction flows</h2>
<table><thead><tr><th>พยากรณ์อะไร</th><th>ใช้ข้อมูลจาก</th><th>ผลไปที่</th><th>capability</th></tr></thead><tbody>
<tr><td>โมเลกุลที่น่าทดลองต่อ</td><td>ผลคัดกรองใน ELN/LIMS · โครงสร้าง · ข้อมูลผลิตได้จริง</td><td>รายการทดลองรอบถัดไปให้นักวิจัยเลือก</td><td>B2.3 → B2.1 → B2.2</td></tr>
<tr><td>ความเร็วการรับอาสาสมัคร</td><td>ข้อมูลสถานวิจัยใน CTMS · ผลการศึกษาเดิม</td><td>เลือกหรือเพิ่มสถานวิจัย และแผนยาทดลอง</td><td>D1.1.3 → D1.1.2 → D3.1</td></tr>
<tr><td>ยาทดลองที่แต่ละสถานวิจัยต้องใช้</td><td>การสุ่มใน IRT · วันหมดอายุใน SAP</td><td>เติมยาให้สถานวิจัยก่อนขาดหรือหมดอายุ</td><td>D3.1 → D3.2.3</td></tr>
<tr><td>batch ที่เสี่ยงหลุดเกณฑ์</td><td>ค่ากระบวนการจาก historian · ผล IPC ใน LIMS</td><td>เตือน QA และวิศวกรก่อนเกิด deviation</td><td>F1.1.3 → C3.2.3 → F4.1</td></tr>
<tr><td>เครื่องหรือห้องสะอาดมีปัญหา</td><td>sensor · ผล EM · ประวัติซ่อมใน SAP PM</td><td>ใบงานซ่อมในช่วงที่ไม่กระทบ campaign</td><td>F5.3.3 → F3.2 → G1.1.2</td></tr>
<tr><td>ความต้องการเชิงพาณิชย์และอายุยา</td><td>ยอดขาย · ประมูล · บัญชียา</td><td>แผน campaign ผลิต และจัดสรรเมื่อของขาด</td><td>G1.1 → G1.2 → H1.3</td></tr>
</tbody></table></section>

<section class="panel wide"><h2>กฎของไทยที่กระทบ capability · Thai rules to build in</h2>
<table><thead><tr><th>เรื่อง</th><th>ที่พบ</th><th>สถานะ</th><th>capability</th></tr></thead><tbody>
<tr><td>GMP แบบ PIC/S</td><td>ผู้ผลิตยาในไทยต้องทำตาม GMP ที่สอดคล้อง PIC/S (สรุปของที่ปรึกษา ม.ค. 2026) · อย. ประกาศแผน ATMP ระยะสั้น 2026–2028 มี one stop service และ fast track (<a href="https://www.mavenrs.com/blog/thai-fda-pharmaceutical-drug-registration-thailand">Maven</a> · <a href="https://en.fda.moph.go.th/news/road-to-atmps-thai-fda-affirms-thailand-will-not-be-left-behind">อย.</a>)</td><td class="part">ต้องยืนยันกับตัวประกาศ อย.</td><td class="ids">F4.4.3 · F5 · C3.2</td></tr>
<tr><td>Biosimilar</td><td>แนวทางของ อย. ปี 2013 อิง EMA ต้องมีข้อมูลเปรียบเทียบกับยาต้นแบบและแผนจัดการความเสี่ยง (<a href="https://www.tilleke.com/insights/biosimilars-thailand">Tilleke &amp; Gibbins</a>)</td><td class="part">ยังไม่พบฉบับปรับปรุงหลังปี 2013</td><td class="ids">E1.1 · E1.2.3 · E2.2.2</td></tr>
<tr><td>การทดลองทางคลินิก</td><td>อย. พิจารณาการทดลองระยะ 1–4 ต้องผ่านคณะกรรมการจริยธรรม และลงทะเบียน Thai Clinical Trials Registry (<a href="https://clinregs.niaid.nih.gov/country/thailand">ClinRegs</a>)</td><td class="part">ขั้นตอนและเวลาล่าสุดยังไม่ได้ตรวจ</td><td class="ids">D1.2.1 · E1.2.2 · D3.3</td></tr>
<tr><td>สัตว์ทดลอง เชื้อโรคและพิษจากสัตว์ PDPA ข้อมูลพันธุกรรม</td><td>มี capability รองรับแล้ว</td><td class="todo">ยังไม่ได้ตรวจรายละเอียดกฎ</td><td class="ids">B3.1.1 · I4.1 · I4.3 · B3.3.3</td></tr>
</tbody></table></section>

<section class="panel wide"><h2>บริบทของไทยจากข้อมูลสาธารณะ · Public context</h2>
<table><tbody>
<tr><td>นโยบาย</td><td>รัฐผลักดันยาและวัคซีนตามแนวคิด BCG และหานักลงทุนผลิตยาในประเทศ (GTAI ม.ค. 2026) · ข่าว 12 ก.ย. 2026 เรื่องเป้าวิจัยยา 1 แสนล้านบาท (อ่านแค่หัวข่าว)</td><td class="ids"><a href="https://www.gtai.de/de/trade/thailand-wirtschaft/pharmaindustrie">GTAI</a> · <a href="https://www.nationthailand.com/news/policy/40070956">Nation</a></td></tr>
<tr><td>ตัวอย่างบริษัท</td><td>Siam Bioscience (โรงงานที่บริษัทบอกว่าได้ EU GMP และร่วมกับ eXmoor ทำศูนย์ cell &amp; gene therapy) · BioNet-Asia (วัคซีน โรงงานอยุธยา ข้อมูลค่อนข้างเก่า)</td><td class="ids"><a href="https://www.nationthailand.com/pr-news/40055903">Nation</a> · <a href="https://www.technologynetworks.com/tn/product-news/exmoor-pharma-and-siam-bioscience-form-strategic-partnership-to-establish-leading-cell-and-gene-405297">Technology Networks</a> · <a href="https://www.nationthailand.com/business/30198682">Nation (BioNet)</a></td></tr>
<tr><td>ระบบที่ใช้</td><td>แผนที่นี้ไม่ได้อิงบริษัทใด และไม่ได้ระบุว่าใครใช้ระบบใด</td><td class="ids todo">ไม่ได้ตรวจ</td></tr>
</tbody></table></section>

<p class="foot">ร่าง (ตัวอย่าง) เขียนเองจากความรู้ทั่วไปด้าน biopharma ไม่ได้คัดลอกโมเดลแบบเสียเงินของผู้ใด และไม่ใช่ข้อมูลภายในของบริษัทใด · ชื่อระบบเป็นประเภท ต้องยืนยันกับทีมไอทีและ QA ก่อนออกแบบ integration หรือ validation</p>
</main>
<textarea id="csv" hidden>{e(csv_text)}</textarea>
<script>{{
const q=document.getElementById('q'),wall=document.getElementById('wall'),hits=document.getElementById('hits');
const l2s=[...wall.querySelectorAll('.l2')];const fs=[...document.querySelectorAll('.f')];
const run=()=>{{const t=q.value.trim().toLowerCase();const act=fs.filter(b=>b.getAttribute('aria-pressed')==='true').map(b=>b.dataset.f);
 const fOK=el=>act.every(f=>(el.dataset.b||'').includes(' '+f+' '));const filt=!!(t||act.length);let n=0;
 for(const d of l2s){{const self=!t||d.dataset.s.includes(t);let any=false;
  for(const l3 of d.querySelectorAll('.l3')){{const s3=!t||self||l3.dataset.s.includes(t);let a4=false;
   for(const li of l3.querySelectorAll('li')){{const m=!t||self||l3.dataset.s.includes(t)||li.dataset.s.includes(t);li.classList.toggle('hide',!m);if(t&&li.dataset.s.includes(t))a4=true;}}
   const show=(s3||a4)&&fOK(l3);l3.classList.toggle('hide',!show);if(show)any=true;}}
  d.classList.toggle('hide',!any);d.open=filt&&any;if(any&&filt)n++;}}
 for(const s of wall.querySelectorAll('.dom'))s.classList.toggle('hide',![...s.querySelectorAll('.l2')].some(x=>!x.classList.contains('hide')));
 hits.textContent=filt?('พบ '+n+' L2'):'';}};
q.addEventListener('input',run);
fs.forEach(b=>b.addEventListener('click',()=>{{b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')==='true'?'false':'true');run();}}));
document.getElementById('open').addEventListener('click',()=>l2s.forEach(d=>d.open=true));
document.getElementById('close').addEventListener('click',()=>l2s.forEach(d=>d.open=false));
document.getElementById('copy').addEventListener('click',async()=>{{const t=document.getElementById('toast');
 try{{await navigator.clipboard.writeText(document.getElementById('csv').value);t.textContent='คัดลอกแล้ว วางใน Excel ได้';}}catch(err){{t.textContent='คัดลอกไม่ได้ในหน้านี้';}}}});
}}</script></body></html>'''
(out / f'{base}.html').write_text(page)
print(counts, {k: sum(1 for r in l3 if k in r['build']) for k in SURF}, {s: sum(1 for r in l2s if s in r['sys']) for s in SYS})
