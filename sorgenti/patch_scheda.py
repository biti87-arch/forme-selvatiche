#!/usr/bin/env python3
"""Scheda completa per l'app Forme Selvatiche (v1.1).

Uso: python3 -I patch_scheda.py <percorso di www/index.html>
Applica le sostituzioni sul file, con un assert su ognuna (ogni testo cercato
deve comparire una volta sola).
"""
import re
import sys

PATH = sys.argv[1]
s = open(PATH, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f"trovato {n} volte (attese {count}): {old[:80]!r}"
    s = s.replace(old, new)


# ---------------------------------------------------------------- tabelle incantesimi
md = open(sys.argv[2], encoding="utf-8").read().split("\n") if len(sys.argv) > 2 else None
assert md, "serve il percorso di Tabelle_incantesimi_Vol2_riferimento_v3.md"


def tab(title):
    i = md.index(title)
    rows = []
    for l in md[i:i + 26]:
        m = re.match(r"\| (\d+) \|(.*)\|$", l)
        if m:
            rows.append([c.strip().replace("R", "") for c in m.group(2).split("|")])
    assert len(rows) == 20, title
    return rows


i9 = md.index("## 4. TIER 9 — incantatore fino al 9° livello di magia")
con = tab_i = None
md = md[i9:]
con = tab("### Incantesimi conosciuti")
gio = tab("### Incantesimi lanciabili al giorno")
js_tab = lambda r: "[" + ",".join("[" + ",".join(f'"{c}"' for c in row) + "]" for row in r) + "]"

# ---------------------------------------------------------------- costanti e funzioni nuove
NUOVO = r'''/* ------------------------------------------------------------ scheda completa */
// Abilità del sistema (Vol. 1 2.5.6): [nome, caratteristica, solo con addestramento, penalità d'armatura (Nuotare doppia), background]
const ABIL=[["Acrobazia","Des",0,1,0],["Artista della fuga","Des",0,1,0],["Camuffare","Car",0,0,0],["Cavalcare","Des",0,1,0],
 ["Conoscenze (arcane)","Int",1,0,0],["Conoscenze (dungeon)","Int",1,0,0],["Conoscenze (generali)","Int",1,0,1],["Conoscenze (ingegneria)","Int",1,0,1],["Conoscenze (natura)","Int",1,0,0],["Conoscenze (nobiltà)","Int",1,0,1],["Conoscenze (proibite)","Int",1,0,0],["Conoscenze (religioni)","Int",1,0,0],["Conoscenze (scientifiche)","Int",1,0,1],["Conoscenze (storia e leggende)","Int",1,0,1],
 ["Diplomazia","Car",0,0,0],["Disattivare congegni","Des",1,1,0],["Furtività","Des",0,1,0],["Intimidire","Car",0,0,0],["Intrattenere","Car",0,0,1],["Intuizione","Sag",0,0,0],["Nuotare","For",0,2,0],["Percezione","Sag",0,0,0],
 ["Pilotare imbarcazioni","Des",0,0,1],["Pilotare mezzi terrestri","Des",0,0,1],["Professione","Sag",1,0,1],["Professione 2","Sag",1,0,1],["Raggirare","Car",0,0,0],["Rapidità di mano","Des",1,1,1],["Sapienza magica","Int",1,0,0],["Scalare","For",0,1,0],["Sopravvivenza","Sag",0,0,0],["Utilizzare congegni magici","Car",1,0,0],["Valutare","Int",0,0,1],["Volare","Des",0,1,0]];
// Abilità di classe (Vol. 2 2.5.23)
const ABIL_CLS={druido:["Cavalcare","Conoscenze (natura)","Nuotare","Percezione","Professione","Sapienza magica","Scalare","Sopravvivenza","Volare"],
 morfico:["Acrobazia","Cavalcare","Conoscenze (natura)","Furtività","Intimidire","Nuotare","Percezione","Professione","Scalare","Sopravvivenza"]};
const ABIL_NAMES=ABIL.map(a=>a[0]).filter(n=>!/^Professione/.test(n));
// Talenti del Vol. 5 3.0.2 calcolati dall'app
const TAL_FISSI=[["iniz","Iniziativa migliorata","+4 Iniziativa"],["rob","Robustezza","+3 PF, +1 per DV oltre il 3°"],["rifl","Riflessi fulminei","+2 Riflessi"],["temp","Tempra possente","+2 Tempra"],["vol","Volontà di ferro","+2 Volontà"],["sch","Schivare","+1 di schivare alla CA"]];
const TAL_ABIL=[["acrobatico","Acrobatico",["Acrobazia","Volare"]],["allerta","Allerta",["Intuizione","Percezione"]],["atletico","Atletico",["Nuotare","Scalare"]],["autosuff","Autosufficiente",["Professione (cerusico)","Sopravvivenza"]],["furtivo","Furtivo",["Artista della fuga","Furtività"]],["ingann","Ingannevole",["Camuffare","Raggirare"]],["strada","Intelligenza da strada",["Conoscenze (generali)","Intuizione"]],["manolesta","Manolesta",["Disattivare congegni","Rapidità di mano"]],["persuas","Persuasivo",["Diplomazia","Intimidire"]]];
// Incantesimi del Druido (incantatore di 9° livello: Tabelle incantesimi del Vol. 2), livelli di magia 0-9 per livello di classe 1-20
const INC_CON=__INC_CON__;
const INC_GIO=__INC_GIO__;
const talOf=p=>p.tal||{};
function withTal(pg){const t=talOf(pg);if(!t.iniz&&!t.rifl&&!t.temp&&!t.vol&&!t.sch)return pg;
  return {...pg,bonus:{...pg.bonus,iniz:(+pg.bonus.iniz||0)+(t.iniz?4:0),tsRif:(+pg.bonus.tsRif||0)+(t.rifl?2:0),tsTem:(+pg.bonus.tsTem||0)+(t.temp?2:0),tsVol:(+pg.bonus.tsVol||0)+(t.vol?2:0)},
    ca:{...pg.ca,sch:(+pg.ca.sch||0)+(t.sch?1:0)}}}
const robPF=pg=>talOf(pg).rob?3+Math.max(0,totL(pg)-3):0;
const usaDadi=pg=>pg.pfDadi!==""&&pg.pfDadi!=null;
function pfBase(pg){return usaDadi(pg)?(+pg.pfDadi||0)+mod(+pg.car.Cos||10)*totL(pg)+robPF(pg)+(+pg.pfAltri||0):(+pg.pf||0)}
function splitTop(t){const out=[];let d=0,cur="";for(const c of t){if(c==="(")d++;if(c===")")d--;if((c===","||c===";")&&d===0){out.push(cur.trim());cur=""}else cur+=c}if(cur.trim())out.push(cur.trim());return out}
// bonus razziali della forma: incondizionati in r, situazionali in cond
function formBon(txt,size){const r={},cond=[];if(!txt)return {r,cond};
  const names=["Iniziativa"].concat(ABIL_NAMES).sort((a,b)=>b.length-a.length);
  splitTop(txt).forEach(part=>{const m=/^\+(\d+)\s+(?:a |ad |alle prove di )?(.*)$/.exec(part);if(!m)return;const v=+m[1];let rest=m[2];
    const nm=names.find(n=>rest.startsWith(n));if(!nm)return;rest=rest.slice(nm.length).trim();
    const sz=/^\((Minuscola|Piccola|Media|Grande|Enorme|Mastodontica)\)$/.exec(rest);
    if(sz){if(sz[1]===size)r[nm]=Math.max(r[nm]||0,v);return}
    if(rest===""||rest==="automatico"){r[nm]=Math.max(r[nm]||0,v);return}
    const pc=/^\((\+\d+.*)\)$/.exec(rest);
    if(pc){r[nm]=Math.max(r[nm]||0,v);cond.push(`${nm} ${pc[1]}`);return}
    cond.push(`${nm} +${v} ${rest.replace(/^\((.*)\)$/,"$1")}`)});
  return {r,cond}}
function skLabel(nome,a){return /^Professione/.test(nome)?"Professione"+(a&&a.nome?` (${a.nome})`:""):nome}
function skIsCls(p,nome){const a=(p.abil||{})[nome]||{};return a.cls!=null?!!a.cls:(ABIL_CLS[p.classe]||[]).includes(nome)}
// punti abilità: (4 + Int) per livello di classe, +2 di background (Vol. 1), più quelli di altre classi a mano
function skillPts(p){const L=p.livello,ab=p.abil||{};const n=Math.max(1,4+mod(+p.car.Int||10))*L+(+p.puntiExtra||0),b=2*L;
  let tot=0,bg=0;const TL=totL(p),over=[];ABIL.forEach(([nome,,,,isBg])=>{const g=+(ab[nome]||{}).g||0;tot+=g;if(isBg)bg+=g;if(g>TL)over.push(skLabel(nome,ab[nome]))});
  const bgUsed=Math.min(b,bg);return {n,b,nUsed:tot-bgUsed,bgUsed,over,TL}}
function attNames(){if(attNames.c)return attNames.c;const s=new Set(["Artigli","Schianti","Chele","Colpo senz'armi"]);
  FORME.forEach(f=>Object.values(f.attacchi||{}).forEach(z=>(z.alts||[]).forEach(alt=>alt.forEach(a=>s.add(canon(a.name))))));
  return attNames.c=[...s].sort((a,b)=>a.localeCompare(b,"it"))}
const sameAtt=(x,a)=>!!x&&(x.toLowerCase()===(a.name||"").toLowerCase()||x.toLowerCase()===(a.canon||canon(a.name||"")).toLowerCase());
// armi impugnate in forma naturale
function armiNat(pg,B,For,Des,szM,enl){const mel=[],dist=[];const bt=+pg.bonus.txc||0,bd=+pg.bonus.danni||0,g=pg._paG||0,af=talOf(pg).af||"";
  (pg.armi||[]).filter(w=>w&&w.dado).forEach(w=>{const pot=+w.pot||0,foc=af&&w.nome&&af.toLowerCase()===w.nome.toLowerCase()?1:0;const d=wScale(w.dado,enl?1:0);const n=babAttacks(B);
    const it=tx=>Array.from({length:n},(_,i)=>tx-5*i);
    if(w.tipo==="distanza"){const tx=B+Des+szM+bt+pot+foc,tot=pot+bd;
      dist.push({n:1,name:w.nome||"Arma a distanza",dice:d,tx,iter:it(tx),dmg:d+(tot?sg(tot).replace("−","-"):""),crit:w.crit||null,extra:[],tags:["arma impugnata"].concat(foc?["Arma focalizzata"]:[]),detail:[`potenziamento ${sg(pot)}`,"nessun modificatore di Forza"]});return}
    const two=w.tipo==="due",tx=B+For+szM+bt+pot+foc-g,sp=two?(For<0?For:Math.floor(For*1.5)):For,pa=g?(two?3*g:2*g):0,tot=sp+pot+bd+pa;
    mel.push({n:1,name:w.nome||"Arma",dice:d,tx,iter:it(tx),dmg:d+(tot?sg(tot).replace("−","-"):""),crit:w.crit||null,extra:[],tags:[two?"a due mani":"arma impugnata"].concat(foc?["Arma focalizzata"]:[]),
      detail:[`${two?"1½":""}For ${sg(sp)}`,`potenziamento ${sg(pot)}`].concat(bd?[`altri ${sg(bd)}`]:[],pa?[`Attacco Poderoso ${sg(pa)}`]:[])})});
  return {mel,dist}}
// usi giornalieri della trasformazione (Vol. 2: Forma selvatica del Druido, Mutaforma del Morfico)
function usiForma(p){const L=p.livello;
  if(p.classe==="druido"){if(!effDruid(p))return null;return {nome:"Forma selvatica",max:L>=20?null:1+Math.floor(L/2),durata:L>=11?"1 ora":L>=7?"10 minuti":"1 minuto"}}
  if(L<4)return null;return {nome:"Mutaforma",max:Math.max(0,Math.floor(L/2)+mod(+p.car.Sag||10)),durata:L>=11?"1 ora":"10 minuti"}}
function pfStato(p,R){const max=R.pfMax,feM=Math.ceil(max/2),faM=Math.floor(max/2),s=p.stato||{};
  const fa=Math.max(0,faM-(+s.fat||0)),fe=Math.max(0,feM-(+s.fer||0)),tmp=Math.max(0,R.pfTemp-(+s.tmp||0));
  return {max,feM,faM,fa,fe,tmp,over:Math.max(0,(+s.fer||0)-feM)}}
'''
NUOVO = NUOVO.replace("__INC_CON__", js_tab(con)).replace("__INC_GIO__", js_tab(gio))
rep("function withBuffs(pg){", NUOVO + "function withBuffs(pg){")

# ---------------------------------------------------------------- buildAttacks: talenti sugli attacchi naturali
rep("""  const dmgCount=list.filter(a=>a.dice&&!a.noroll).reduce((s,a)=>s+a.n,0);""",
    """  const TT=talOf(pg);
  if(TT.anm)list.forEach(a=>{if(sameAtt(TT.anm,a)&&a.dice&&!a.noroll){a.dice=wScale(a.dice,1);a.tags.push("Attacco naturale migliorato")}});
  if(TT.af)list.forEach(a=>{if(sameAtt(TT.af,a))a.tags.push("Arma focalizzata")});
  const dmgCount=list.filter(a=>a.dice&&!a.noroll).reduce((s,a)=>s+a.n,0);""")
rep("""    const tx=B+am+(T?T.txc:0)+ex-(a.sec?5:0)+(opts.human?(opts.szM||0):0)-(melee?pg_:0);""",
    """    const tx=B+am+(T?T.txc:0)+ex-(a.sec?5:0)+(opts.human?(opts.szM||0):0)-(melee?pg_:0)+(sameAtt(TT.af,a)?1:0);""")

# ---------------------------------------------------------------- computeSheet
rep("""  pg=withBuffs(pg);const TL=totL(pg);""", """  pg=withBuffs(withTal(pg));const TL=totL(pg);""")
rep("""  if(human){
    const arb=pg.archetipo==="arboreo";""", """  if(human&&cls==="druido"){routines=[];atkNotes=[]}
  else if(human){
    const arb=pg.archetipo==="arboreo";""")
rep("""  // nexus: onda energetica e attacco energetico""", """  if(human){const W=armiNat(pg,B,For,Des,szM,enl);if(W.mel.length)routines.push(W.mel);dist.push(...W.dist)}
  // nexus: onda energetica e attacco energetico""")
rep("""  CUR_ENL=false;
  return {paG:pg._paG||0,""", """  // abilità
  const FB=human?{r:{},cond:[]}:formBon(f.bonus,size);
  const spd={};spParts.forEach(x=>{if(x.name&&x.v)spd[x.name]=1});
  const pen=(armorOn?Math.abs(+pg.arm.pen||0):0)+(shieldOn?Math.abs(+pg.ca.scuPen||0):0);
  const tal=talOf(pg), ab=pg.abil||{};
  const szSk=T?{Furtività:T.furt||0,Volare:T.volo||0}:(hSz==="Piccola"?{Furtività:4,Volare:2}:hSz==="Grande"?{Furtività:-4,Volare:-2}:{});
  const carD={For:dM.For||0,Des:dM.Des||0};
  const abil=ABIL.map(([nome,car,tr,acp])=>{const a=ab[nome]||{};const g=+a.g||0;const isCls=skIsCls(pg,nome);
    const parts=[];let tot=0;const add=(v,t)=>{if(v){tot+=v;parts.push(`${t} ${sg(v)}`)}};
    add(g,"gradi");if(isCls&&g>0)add(3,"di classe");
    add(mod(E(car))+(carD[car]||0),car);
    let rz=FB.r[nome]||0;if(spd[nome]&&rz<8){rz=8;add(8,"velocità di "+nome)}else add(rz,"razziale della forma");
    add(szSk[nome]||0,"taglia");
    if(nome==="Furtività"&&has(36))add(4,"Mimetismo");
    if(nome==="Percezione"&&has(5))add(3,"Vigilanza");
    if(a.af)add(g>=10?6:3,"Abilità focalizzata");
    TAL_ABIL.forEach(([k,n,sk])=>{if(tal[k]&&(sk.includes(nome)||(/^Professione/.test(nome)&&sk.includes("Professione (cerusico)")&&/cerusico/i.test(a.nome||""))))add(g>=10?4:2,n)});
    if(acp&&pen)add(-pen*acp,acp===2?"armatura (doppia)":"armatura");
    add(+a.v||0,"varie");
    return {nome,label:skLabel(nome,a),car,tot,parts,cls:isCls,g,usable:!tr||g>0}});
  const inizF=FB.r.Iniziativa||0;
  CUR_ENL=false;
  return {abil,skCond:FB.cond,pfMax:pfBase(pg)+pfExtra,inizF,paG:pg._paG||0,""")
rep("""CA,touch,flat,caCalc,BMC,DMC,TS,iniz,pfExtra,""", """CA,touch,flat,caCalc,BMC,DMC,TS,iniz:iniz+inizF,pfExtra,""")

# ---------------------------------------------------------------- stato: migrazione
rep("""  c.ca=c.ca||{};if(c.ca.scudo==null)c.ca.scudo=0;c.arm=c.arm||{};if(c.arm.scudoSelv==null)c.arm.scudoSelv=false;return c}""",
    """  c.ca=c.ca||{};if(c.ca.scudo==null)c.ca.scudo=0;c.arm=c.arm||{};if(c.arm.scudoSelv==null)c.arm.scudoSelv=false;
  c.tal=c.tal||{};c.abil=c.abil||{};c.armi=c.armi||[];c.stato=c.stato||{};if(c.pfDadi==null)c.pfDadi="";return c}""")
rep("""  morfico:{aspetti:[],minori:[],evoluzioni:[]},vista:null}}""",
    """  morfico:{aspetti:[],minori:[],evoluzioni:[]},vista:null,pfDadi:"",pfAltri:"",tal:{},abil:{},armi:[],stato:{}}}""")

# ---------------------------------------------------------------- Personaggio: campi nuovi
rep("""      ${num("ca-alt","Altri bonus CA",p.ca.altro,"",true)}
    </div>""", """      ${num("ca-alt","Altri bonus CA",p.ca.altro,"",true)}
      ${num("a-pen","Penalità armatura",p.arm.pen,'min="0" placeholder="0"')}
      ${num("ca-spen","Penalità scudo",p.ca.scuPen,'min="0" placeholder="0"')}
    </div>""")
rep("""Senza, si fonde nel corpo e non conta.""", """Senza, si fonde nel corpo e non conta (e nemmeno la sua penalità alle abilità).""")
rep("""      ${num("f-pf","PF totali (Ferita + Fatica)",p.pf)}""",
    """      ${num("f-pfd","Somma dei tiri dei DV",p.pfDadi,'placeholder="es. 38"')}
      ${num("f-pfa","PF extra",p.pfAltri)}
      ${num("f-pf","PF totali a mano",p.pf,usaDadi(p)?'disabled placeholder="dai tiri"':"")}""")
rep("""      ${p.classe==="morfico"?num("f-vel","Velocità base (m)",p.vel,'step="1.5"'):""}
    </div>
  </div>""", """      ${num("f-vel","Velocità base (m)",p.vel,'step="1.5"')}
      ${num("f-ptx","Punti abilità di altre classi",p.puntiExtra)}
    </div>
    <p class="hint" style="margin-top:8px" id="pf-hint">${pfHint(p)}</p>
  </div>
  ${armiBox(p)}
  ${talBox(p)}
  ${abilBox(p)}""")

RENDER_PG_HELPERS = r'''function pfHint(p){if(!usaDadi(p))return "Inserisci la somma dei tiri dei Dadi Vita (il 1° livello al massimo): l'app aggiunge Cos, Robustezza e i PF extra. Oppure scrivi il totale a mano.";
  const TL=totL(p),c=mod(+p.car.Cos||10),r=robPF(p),x=+p.pfAltri||0,t=pfBase(p);
  return `PF in forma naturale: <b>${t}</b> = tiri ${+p.pfDadi||0} + Cos ${sg(c*TL)} (${sg(c)} × ${TL} DV)${r?` + Robustezza ${sg(r)}`:""}${x?` + extra ${sg(x)}`:""} → Ferita <b>${Math.ceil(t/2)}</b> · Fatica <b>${Math.floor(t/2)}</b>.`}
function armiBox(p){const A=p.armi||[];
  return `<div class="box"><h2>Armi in forma naturale</h2>
    <p class="hint">Armi impugnate quando non sei trasformato: l'app calcola tiri per colpire e danni. In forma selvatica si fondono nel corpo.</p>
    ${A.map((w,i)=>`<div class="mrow" style="border-top:1px solid var(--line,#ccc);padding-top:8px;margin-top:8px"><div class="grid">
      <div class="field"><label for="w${i}-nome">Arma</label><input type="text" id="w${i}-nome" data-w="${i}" data-k="nome" value="${esc(w.nome||"")}" placeholder="es. scimitarra"></div>
      <div class="field"><label for="w${i}-dado">Dado di danno</label><input type="text" id="w${i}-dado" data-w="${i}" data-k="dado" value="${esc(w.dado||"")}" placeholder="es. 1d6"></div>
      <div class="field"><label for="w${i}-crit">Critico</label><input type="text" id="w${i}-crit" data-w="${i}" data-k="crit" value="${esc(w.crit||"")}" placeholder="es. 18-20/×2"></div>
      <div class="field"><label for="w${i}-pot">Potenziamento</label><input type="number" inputmode="numeric" id="w${i}-pot" data-w="${i}" data-k="pot" value="${w.pot??""}"></div>
      <div class="field"><label for="w${i}-tipo">Uso</label><select id="w${i}-tipo" data-w="${i}" data-k="tipo">${[["mischia","mischia, una mano"],["due","mischia, due mani"],["distanza","a distanza"]].map(([v,l])=>`<option value="${v}"${(w.tipo||"mischia")===v?" selected":""}>${l}</option>`).join("")}</select></div>
    </div><button type="button" class="btn" data-wdel="${i}" style="margin-top:6px">Rimuovi arma</button></div>`).join("")}
    ${A.length<4?`<button type="button" class="btn" id="w-add" style="margin-top:10px">+ Aggiungi arma</button>`:""}</div>`}
function talBox(p){const t=talOf(p);
  return `<div class="box"><h2>Talenti</h2>
    <p class="hint">Quelli spuntati entrano nei calcoli della scheda (nomi del Vol. 5). Abilità focalizzata si spunta nella tabella delle abilità (colonna AF).</p>
    <div class="tlist">${TAL_FISSI.map(([k,n,d])=>`<label class="check"><input type="checkbox" data-tal="${k}"${t[k]?" checked":""}><span><b>${n}</b> <span class="muted">${d}</span></span></label>`).join("")}
    ${TAL_ABIL.map(([k,n,sk])=>`<label class="check"><input type="checkbox" data-tal="${k}"${t[k]?" checked":""}><span><b>${n}</b> <span class="muted">+2 ${sk.join(" e ")} (+4 con 10 gradi)</span></span></label>`).join("")}</div>
    <div class="grid" style="margin-top:10px">
      <div class="field"><label for="t-af">Arma focalizzata</label><input type="text" id="t-af" list="dl-att" value="${esc(t.af||"")}" placeholder="es. Morso"></div>
      <div class="field"><label for="t-anm">Attacco naturale migliorato</label><input type="text" id="t-anm" list="dl-att" value="${esc(t.anm||"")}" placeholder="es. Artigli"></div>
    </div>
    <datalist id="dl-att">${attNames().concat((p.armi||[]).map(w=>w.nome).filter(Boolean)).map(n=>`<option value="${esc(n)}">`).join("")}</datalist>
    <p class="hint" style="margin-top:6px">Arma focalizzata: +1 al TxC con l'attacco o l'arma indicati. Attacco naturale migliorato: il dado di quell'attacco naturale sale di un passo.</p>
    <div class="field" style="margin-top:10px"><label for="t-altri">Altri talenti</label><textarea id="t-altri" class="plain" placeholder="Un talento per riga">${esc(p.talAltri||"")}</textarea></div></div>`}
function ptsTxt(p){const P=skillPts(p);
  return `Punti abilità: normali <b class="${P.nUsed>P.n?"bad":""}">${P.nUsed}/${P.n}</b> · background <b>${P.bgUsed}/${P.b}</b>${P.over.length?` · <span class="bad">gradi oltre il massimo (${P.TL}): ${esc(P.over.join(", "))}</span>`:""}`}
function abilBox(p){const ab=p.abil||{};
  return `<div class="box"><h2>Abilità</h2>
    <p class="hint">Gradi, abilità di classe (Cl, +3 con almeno 1 grado), Abilità focalizzata (AF) e bonus vari (oggetti, razza). Il totale per ogni forma è nella scheda.</p>
    <p class="hint" style="margin-top:6px" id="sk-pts">${ptsTxt(p)}</p>
    <div class="skhead"><span>Abilità</span><span>Cl</span><span>Gradi</span><span>AF</span><span>Varie</span></div>
    ${ABIL.map(([nome,car,tr,,bg])=>{const a=ab[nome]||{};const pr=/^Professione/.test(nome);
      return `<div class="skrow"><span class="skn">${pr?`<input type="text" data-sk="${esc(nome)}" data-k="nome" value="${esc(a.nome||"")}" placeholder="${nome==="Professione"?"Professione (di classe)":"Seconda professione"}" aria-label="${esc(nome)}">`:esc(nome)}<small> ${car}${tr?" · solo add.":""}${bg?" · bg":""}</small></span>
      <input type="checkbox" data-skc="${esc(nome)}"${skIsCls(p,nome)?" checked":""} aria-label="${esc(nome)} di classe">
      <input type="number" inputmode="numeric" min="0" data-sk="${esc(nome)}" data-k="g" value="${a.g||""}" aria-label="Gradi in ${esc(nome)}">
      <input type="checkbox" data-skaf="${esc(nome)}"${a.af?" checked":""} aria-label="Abilità focalizzata: ${esc(nome)}">
      <input type="number" inputmode="numeric" data-sk="${esc(nome)}" data-k="v" value="${a.v||""}" aria-label="Bonus vari a ${esc(nome)}"></div>`}).join("")}
  </div>`}
'''
rep("function setv(path,val){", RENDER_PG_HELPERS + "function setv(path,val){")

rep("""  const map={"a-bon":"arm.bonus",""", """  const map={"f-pfd":"pfDadi","f-pfa":"pfAltri","a-pen":"arm.pen","ca-spen":"ca.scuPen","f-ptx":"puntiExtra","a-bon":"arm.bonus",""")
rep("""  for(const id in map)on(id,"input",e=>{setv(map[id],e.target.value===""?"":+e.target.value);renderSoft()});""",
    """  for(const id in map)on(id,"input",e=>{setv(map[id],e.target.value===""?"":+e.target.value);renderSoft();pgLive()});
  on("f-pfd","change",()=>renderPG());
  p.tal=p.tal||{};p.abil=p.abil||{};p.armi=p.armi||[];
  const P=$("p-pg");
  P.querySelectorAll("[data-tal]").forEach(el=>el.addEventListener("change",()=>{p.tal[el.dataset.tal]=el.checked;save();renderSoft();pgLive()}));
  [["t-af","af"],["t-anm","anm"]].forEach(([id,k])=>on(id,"input",e=>{p.tal[k]=e.target.value.trim();save();renderSoft()}));
  on("t-altri","input",e=>{p.talAltri=e.target.value;save();renderSoft()});
  const sk=n=>p.abil[n]=p.abil[n]||{};
  P.querySelectorAll("[data-sk]").forEach(el=>el.addEventListener("input",()=>{const k=el.dataset.k;sk(el.dataset.sk)[k]=k==="nome"?el.value:(el.value===""?"":+el.value);save();renderSoft();pgLive()}));
  P.querySelectorAll("[data-skc]").forEach(el=>el.addEventListener("change",()=>{sk(el.dataset.skc).cls=el.checked;save();renderSoft()}));
  P.querySelectorAll("[data-skaf]").forEach(el=>el.addEventListener("change",()=>{sk(el.dataset.skaf).af=el.checked;save();renderSoft()}));
  on("w-add","click",()=>{p.armi.push({nome:"",dado:"",tipo:"mischia"});save();renderPG();renderSoft()});
  P.querySelectorAll("[data-wdel]").forEach(el=>el.addEventListener("click",()=>{p.armi.splice(+el.dataset.wdel,1);save();renderPG();renderSoft()}));
  P.querySelectorAll("[data-w]").forEach(el=>el.addEventListener(el.tagName==="SELECT"?"change":"input",()=>{const w=p.armi[+el.dataset.w],k=el.dataset.k;w[k]=k==="pot"?(el.value===""?"":+el.value):el.value;save();renderSoft()}));""")
rep("""  CARS.forEach(k=>on("c-"+k,"input",e=>{setv("car."+k,+e.target.value||0);$("m-"+k).textContent=sg(mod(+e.target.value||0));renderSoft()}));""",
    """  CARS.forEach(k=>on("c-"+k,"input",e=>{setv("car."+k,+e.target.value||0);$("m-"+k).textContent=sg(mod(+e.target.value||0));renderSoft();pgLive()}));""")
rep("""function renderSoft(){renderTop();renderForme();renderScheda()}""",
    """function renderSoft(){renderTop();renderForme();renderScheda()}
function pgLive(){const p=pg(),a=$("sk-pts"),b=$("pf-hint");if(a)a.innerHTML=ptsTxt(p);if(b)b.innerHTML=pfHint(p)}""")

# ---------------------------------------------------------------- Forme: forma naturale anche per il druido
rep("""  if(p.classe==="morfico"){
    const sel=v.kind==="naturale";
    html+=`<div class="frow nat"><div class="fn">Forma naturale</div><div class="sp">Armi morfiche, forme minori ed evoluzioni senza trasformarsi</div>""",
    """  {const sel=v.kind==="naturale";
    html+=`<div class="frow nat"><div class="fn">Forma naturale</div><div class="sp">${p.classe==="morfico"?"Armi morfiche, forme minori ed evoluzioni senza trasformarsi":"Armi impugnate e incantesimi, senza trasformarsi"}</div>""")
rep("""    if(!p.morfico.aspetti.length) html+=""", """    if(p.classe==="morfico"&&!p.morfico.aspetti.length) html+=""")

# ---------------------------------------------------------------- Scheda
rep("""  const p=pg(), v=p.vista, el=$("p-scheda");
  let ok=v&&(v.kind==="naturale"?p.classe==="morfico":""",
    """  const p=pg(), v=p.vista||{kind:"naturale"}, el=$("p-scheda");
  let ok=v&&(v.kind==="naturale"?true:""")
rep("""  const pfBase=+p.pf||0;""", """  const pfB=R.pfMax>0, PS=pfStato(p,R);""")
rep("""    ${f?`<div class="sp">${esc(f.specie.join(" · "))}</div>`:`<div class="sp">${esc(p.nome)} · armi morfiche e forme minori</div>`}""",
    """    ${f?`<div class="sp">${esc(f.specie.join(" · "))}</div>`:`<div class="sp">${esc(p.nome)} · ${p.classe==="morfico"?"armi morfiche e forme minori":"armi impugnate e incantesimi"}</div>`}""")
rep("""    <div class="stat"><div class="k">Punti Ferita · Fatica</div><div class="v">${pfBase?`${Math.ceil((pfBase+R.pfExtra)/2)} · ${Math.floor((pfBase+R.pfExtra)/2)}`:"—"}</div><div class="s">${pfBase?`totale ${pfBase+R.pfExtra}${R.pfExtra?" ("+esc(R.pfNote)+")":" (invariati)"}`:"inseriscili in Personaggio"}${R.pfTemp?` · <b>temporanei +${R.pfTemp}</b>`:""}</div></div>""",
    """    <div class="stat"><div class="k">Punti Ferita · Fatica</div><div class="v">${pfB?`${PS.fe} · ${PS.fa}`:"—"}</div><div class="s">${pfB?`massimo ${PS.feM} · ${PS.faM}${R.pfExtra?" ("+esc(R.pfNote)+")":""}`:"inseriscili in Personaggio"}${R.pfTemp?` · <b>temporanei ${PS.tmp}/${R.pfTemp}</b>`:""}</div></div>""")
rep("""    <div class="stat"><div class="k">Volontà</div><div class="v">${sg(R.TS.vol)}</div></div>
  </div>""", """    <div class="stat"><div class="k">Volontà</div><div class="v">${sg(R.TS.vol)}</div></div>
  </div>
  ${statoBox(p,R,PS)}""")
rep("""    <dt>Abilità</dt><dd>${R.skills.length?R.skills.map(esc).join("<br>"):"nessun modificatore"}</dd>
  </dl>""", """  </dl>""")
rep("""  ${f?`<div class="box"><h2>Capacità straordinarie</h2>""", """  ${abilScheda(p,R)}
  ${incBox(p,R)}
  ${talScheda(p)}
  ${f?`<div class="box"><h2>Capacità straordinarie</h2>""")
rep(""":`<li>Le forme minori non sono effetti di [METAMORFOSI]: conservi equipaggiamento, parola e mani.</li>`}""",
    """:p.classe==="druido"?`<li>Forma naturale: conservi equipaggiamento, parola e incantesimi.</li>`:`<li>Le forme minori non sono effetti di [METAMORFOSI]: conservi equipaggiamento, parola e mani.</li>`}""")
rep("""  el.querySelectorAll("[data-sz]").forEach(b=>""", """  bindStato(p,R);
  el.querySelectorAll("[data-sz]").forEach(b=>""")

SCHEDA_HELPERS = r'''function statoBox(p,R,PS){const s=p.stato||{},U=usiForma(p),TL=R.TL,rifLeft=Math.max(0,TL-(+s.rif||0));
  const dv=p.classe==="druido"?"d8":"d10";
  return `<div class="box stato"><h2>In gioco</h2>
    ${R.pfMax>0?`<div class="pfbars">
      <div><span class="k">Fatica</span><div class="bar"><i style="width:${PS.faM?Math.round(100*PS.fa/PS.faM):0}%"></i></div><b class="num">${PS.fa}/${PS.faM}</b></div>
      <div><span class="k">Ferita</span><div class="bar fer"><i style="width:${PS.feM?Math.round(100*PS.fe/PS.feM):0}%"></i></div><b class="num">${PS.fe}/${PS.feM}</b></div>
      ${R.pfTemp?`<div><span class="k">Temporanei</span><div class="bar tmp"><i style="width:${Math.round(100*PS.tmp/R.pfTemp)}%"></i></div><b class="num">${PS.tmp}/${R.pfTemp}</b></div>`:""}
    </div>
    ${PS.fe===0&&(+s.fer||0)>0?`<div class="warnbox">Punti Ferita esauriti${PS.over?` (${PS.over} danni oltre)`:""}: si applicano le Ferite gravi del Vol. 1.</div>`:""}
    <div class="row" style="margin-top:10px"><input type="number" inputmode="numeric" min="0" id="st-val" placeholder="valore" aria-label="Valore" style="width:90px;flex:0 0 90px">
      <button class="btn danger" type="button" data-st="danno">Danno</button><button class="btn" type="button" data-st="cura">Cura magica</button><button class="btn" type="button" data-st="rif"${rifLeft?"":" disabled"}>Rifiatare</button></div>
    <p class="hint" style="margin-top:6px">Il danno toglie prima i temporanei, poi i Punti Fatica, poi i Punti Ferita. La cura magica ridà prima i Ferita, poi i Fatica. Rifiatare: tira un ${dv} della riserva e scrivi il risultato (solo Fatica); dadi rimasti <b>${rifLeft}/${TL}</b>.</p>`
    :`<p class="hint">Inserisci i Punti Ferita in «Personaggio» per tenerne il conto qui.</p>`}
    ${U?`<div class="row" style="margin-top:10px;justify-content:space-between"><span><b>${U.nome}</b> · ${U.max==null?"a volontà":`usi <b class="num">${Math.max(0,U.max-(+s.usi||0))}/${U.max}</b>`} · durata ${U.durata}</span>
      ${U.max==null?"":`<span class="row"><button class="btn" type="button" data-st="usi-">Usa</button><button class="btn" type="button" data-st="usi+" aria-label="Restituisci un uso">↺</button></span>`}</div>`:""}
    <div class="row" style="margin-top:10px"><button class="btn primary" type="button" data-st="riposo">Riposo di 8 ore</button><button class="btn" type="button" data-st="reset">Azzera tutto</button></div>
    <p class="hint" style="margin-top:6px">Il riposo ripristina i Punti Fatica, ridà ${TL} Punti Ferita (guarigione naturale), la riserva di Rifiatare, gli usi e gli slot del giorno.</p>
  </div>`}
function bindStato(p,R){const el=$("p-scheda");p.stato=p.stato||{};const s=p.stato;
  el.querySelectorAll("[data-st]").forEach(b=>b.addEventListener("click",()=>{const k=b.dataset.st,vi=$("st-val"),x=Math.max(0,Math.floor(+(vi&&vi.value)||0));const PS=pfStato(p,R);
    if(k==="danno"){if(!x)return;let d=x;const t=Math.min(d,PS.tmp);s.tmp=(+s.tmp||0)+t;d-=t;const f=Math.min(d,PS.fa);s.fat=(+s.fat||0)+f;d-=f;s.fer=(+s.fer||0)+d}
    else if(k==="cura"){if(!x)return;let c=x;const h=Math.min(c,+s.fer||0);s.fer=(+s.fer||0)-h;c-=h;s.fat=Math.max(0,(+s.fat||0)-c)}
    else if(k==="rif"){if(!x)return;s.fat=Math.max(0,(+s.fat||0)-x);s.rif=(+s.rif||0)+1}
    else if(k==="usi-"){s.usi=(+s.usi||0)+1}
    else if(k==="usi+"){s.usi=Math.max(0,(+s.usi||0)-1)}
    else if(k==="riposo"){s.fat=0;s.fer=Math.max(0,(+s.fer||0)-R.TL);s.tmp=0;s.rif=0;s.usi=0;s.slot=[];s.sup=0}
    else if(k==="reset"){p.stato={}}
    save();renderScheda()}));
  el.querySelectorAll("[data-slot]").forEach(b=>b.addEventListener("click",()=>{const i=+b.dataset.slot,d=+b.dataset.d;s.slot=s.slot||[];s.slot[i]=Math.max(0,(+s.slot[i]||0)+d);save();renderScheda()}));
  el.querySelectorAll("[data-sup]").forEach(b=>b.addEventListener("click",()=>{s.sup=Math.max(0,(+s.sup||0)+(+b.dataset.sup));save();renderScheda()}));
}
function abilScheda(p,R){const P=skillPts(p);
  return `<div class="box"><h2>Abilità <span class="cnt">${P.nUsed+P.bgUsed} gradi spesi</span></h2>
    <div class="sk">${R.abil.map(a=>`<details class="skr${a.usable?"":" un"}"><summary><span>${esc(a.label)}${a.cls?'<span class="cl">cl</span>':""}</span><b class="num">${a.usable?sg(a.tot):"—"}</b></summary><div class="hint">${a.usable?esc(a.parts.join(", ")||"nessun modificatore"):"solo con addestramento: serve almeno 1 grado"}</div></details>`).join("")}</div>
    ${R.skCond.length?`<p class="hint" style="margin-top:8px"><b>Situazionali della forma:</b> ${esc(R.skCond.join("; "))}.</p>`:""}
    ${R.skills.length?`<p class="hint" style="margin-top:6px">${R.skills.map(esc).join("<br>")}</p>`:""}
    <p class="hint" style="margin-top:6px">Tocca un'abilità per vedere il calcolo. Velocità di Scalare, Nuotare o Volare: +8 (non si somma al bonus razziale della forma).</p>
  </div>`}
function incBox(p,R){if(p.classe!=="druido")return "";const L=p.livello,sM=mod(+p.car.Sag||10),s=p.stato||{},sl=s.slot||[];
  const rows=INC_GIO[L-1].map((g,i)=>{if(g==="")return "";const base=+g,bon=i>0&&sM>=i?1+Math.floor((sM-i)/4):0,tot=base+bon,used=+sl[i]||0;
    return `<tr><td>${i===0?"0":i+"°"}</td><td>${INC_CON[L-1][i]||"—"}</td><td>${base}${bon?` + ${bon}`:""}</td><td class="num"><b>${Math.max(0,tot-used)}</b>/${tot}</td><td>${10+i+sM}</td>
      <td class="slb">${i===0?"":`<button type="button" class="mini" data-slot="${i}" data-d="1" aria-label="Usa uno slot di ${i}° livello">−</button><button type="button" class="mini" data-slot="${i}" data-d="-1" aria-label="Restituisci uno slot di ${i}° livello">+</button>`}</td></tr>`}).join("");
  const supMax=Math.max(1,Math.floor(sM/2)),sup=Math.max(0,supMax-(+s.sup||0));
  return `<div class="box"><h2>Incantesimi</h2>
    ${!R.human?`<div class="warnbox">In forma selvatica non puoi lanciare incantesimi con componenti verbali o somatiche.</div>`:""}
    <table class="inc"><thead><tr><th>Liv.</th><th>Conosciuti</th><th>Al giorno</th><th>Rimasti</th><th>CD</th><th></th></tr></thead><tbody>${rows}</tbody></table>
    <p class="hint" style="margin-top:6px">CD = 10 + livello dell'incantesimo + Saggezza (${sg(sM)}). Al giorno: tabella del Druido + incantesimi bonus da Saggezza. Ogni giorno scegli metà dei conosciuti (per eccesso) da lanciare; quelli di livello 0 sono a volontà.</p>
    <div class="row" style="margin-top:8px;justify-content:space-between"><span class="hint">Slot di livello superiore (½ bonus Sag, minimo 1): <b>${sup}/${supMax}</b></span><span class="row"><button class="btn" type="button" data-sup="1">Usa</button><button class="btn" type="button" data-sup="-1" aria-label="Restituisci">↺</button></span></div>
  </div>`}
function talScheda(p){const t=talOf(p);const n=TAL_FISSI.concat(TAL_ABIL).filter(([k])=>t[k]).map(x=>x[1]);
  if(t.af)n.push(`Arma focalizzata (${t.af})`);if(t.anm)n.push(`Attacco naturale migliorato (mostruosi) (${t.anm})`);
  Object.entries(p.abil||{}).forEach(([k,a])=>{if(a.af)n.push(`Abilità focalizzata (${skLabel(k,a)})`)});
  if(p.pa)n.push("Attacco poderoso");if(p.fFoc)n.push("Forme focalizzate");if(p.fRap)n.push("Forma selvatica rapida");
  const altri=(p.talAltri||"").split("\n").map(x=>x.trim()).filter(Boolean);
  if(!n.length&&!altri.length)return "";
  return `<div class="box"><h2>Talenti</h2><p class="hint" style="color:var(--ink)">${esc(n.concat(altri).join(" · "))}</p>${n.length?`<p class="hint" style="margin-top:6px">I talenti di Personaggio sono già nei numeri della scheda.</p>`:""}</div>`}
'''
rep("function renderScheda(){", SCHEDA_HELPERS + "function renderScheda(){")

rep('''<div class="box"><h2>Attacchi</h2><div class="atk">''', '''<div class="box"><h2>Attacchi</h2><div class="atk">
    ${!R.routines.flat().length&&!R.dist.length?`<p class="hint">Nessun attacco: aggiungi le armi in «Personaggio», riquadro «Armi in forma naturale».</p>`:""}''')

# ---------------------------------------------------------------- Scheda: selettore forma naturale / ultima forma
rep("""  const R=computeSheet(p,v), f=R.f, L=p.livello, si=shapeInfo(p);""",
    """  if(v.kind==="animale")p.ultimaForma={kind:"animale",nome:v.nome,taglia:v.taglia};
  const R=computeSheet(p,v), f=R.f, L=p.livello, si=shapeInfo(p);""")
rep("""<div class="sheethead">${!f&&p.classe""", """<div class="sheethead">${vistaSeg(p,!f)}${!f&&p.classe""")
rep("""<button class="btn primary" type="button" id="go-forme">Vai alle forme</button></div></div>`;""",
    """<button class="btn primary" type="button" id="go-forme">Vai alle forme</button><button class="btn" type="button" id="go-nat">Non trasformato</button></div></div>`;
    $("go-nat").addEventListener("click",()=>{p.vista={kind:"naturale"};save();renderScheda();renderForme()});""")
rep("""  bindStato(p,R);""", """  bindStato(p,R);
  el.querySelectorAll("[data-vk]").forEach(b=>b.addEventListener("click",()=>{if(b.dataset.vk==="nat")p.vista={kind:"naturale"};else if(p.ultimaForma)p.vista={...p.ultimaForma};save();renderScheda();renderForme();window.scrollTo({top:0})}));""")
rep("function statoBox(p,R,PS){", """function vistaSeg(p,nat){const u=p.ultimaForma;
  return `<div class="seg sm vseg" role="group" aria-label="Forma mostrata"><button type="button" data-vk="nat" aria-pressed="${nat}">Non trasformato</button><button type="button" data-vk="forma" aria-pressed="${!nat}"${u?"":" disabled"}>${u?esc(u.nome)+" · "+esc(u.taglia):"Nessuna forma ancora"}</button></div>`}
function statoBox(p,R,PS){""")

# ---------------------------------------------------------------- stile
CSS = """
/* scheda completa */
.tlist{display:flex;flex-direction:column;gap:6px}
.tlist .check{align-items:flex-start}.tlist .check input{margin-top:3px;flex:none}
textarea.plain{font-family:var(--sans);font-size:.92rem;min-height:70px}
.skhead,.skrow{display:grid;grid-template-columns:minmax(0,1fr) 26px 54px 26px 54px;gap:6px;align-items:center}
.skhead{font-size:.72rem;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);font-weight:700;margin-top:10px;padding-bottom:4px;border-bottom:1px solid var(--line)}
.skhead span:not(:first-child){text-align:center}
.skrow{padding:4px 0;border-bottom:1px dotted var(--line)}
.skrow .skn{font-size:.92rem;line-height:1.2}.skrow .skn small{color:var(--muted);font-size:.72rem;white-space:nowrap}
.skrow .skn input{padding:4px 6px;font-size:.9rem}
.skrow input[type=number]{padding:5px 4px;text-align:center}
.skrow input[type=checkbox]{width:18px;height:18px;justify-self:center;accent-color:var(--accent)}
.bad{color:var(--cond)}
.vseg{margin:0 0 10px;max-width:100%;width:fit-content;display:flex}.vseg button{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.vseg button:disabled{opacity:.5;cursor:default}
.sk{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:0 18px}
.skr summary{display:flex;justify-content:space-between;gap:8px;padding:5px 0;border-bottom:1px dotted var(--line);cursor:pointer;list-style:none}
.skr summary::-webkit-details-marker{display:none}
.skr .cl{color:var(--accent2);font-size:.7rem;font-weight:700;margin-left:5px;text-transform:uppercase}
.skr.un summary{color:var(--muted)}
.skr .hint{padding:4px 0 6px}
.pfbars{display:flex;flex-direction:column;gap:6px}
.pfbars > div{display:grid;grid-template-columns:86px 1fr 64px;gap:8px;align-items:center}
.pfbars .k{font-size:.78rem;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);font-weight:700}
.pfbars b{text-align:right}
.bar{height:10px;border-radius:5px;background:var(--surface2);overflow:hidden}
.bar i{display:block;height:100%;background:var(--accent2)}
.bar.fer i{background:var(--cond)}.bar.tmp i{background:var(--gold)}
table.inc{width:100%;border-collapse:collapse;font-size:.92rem}
table.inc th{font-size:.72rem;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);text-align:left;border-bottom:1px solid var(--line);padding:4px 3px}
table.inc td{padding:4px 3px;border-bottom:1px dotted var(--line)}
.slb{white-space:nowrap;text-align:right}
.mini{width:30px;height:30px;border-radius:7px;border:1px solid var(--line);background:var(--surface2);font-weight:700;cursor:pointer;margin-left:4px}
</style>"""
rep("</style>", CSS)

# versione nella testata
rep("""<small>Collana v2.4 · Libri delle Forme Selvatiche""", """<small>Collana v2.5 · Libri delle Forme Selvatiche""")

open(PATH, "w", encoding="utf-8").write(s)
print("ok")
