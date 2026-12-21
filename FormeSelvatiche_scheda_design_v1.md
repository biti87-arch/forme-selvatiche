# Forme Selvatiche · scheda completa · design v1

STATO LAVORO (20/12/2026): contenuto confermato da Massy in chat («procedi pure»). Codice pronto (patch `patch_scheda.py` su `www/index.html`) e versione di prova creata come artifact. **APK e Windows solo dopo la prova di Massy.**

## Decisioni

| # | Tema | Decisione |
|---|---|---|
| A | Forma naturale | Disponibile anche per il Druido (prima solo il Morfico). È la scheda predefinita quando non è scelta una forma. |
| B | Armi in forma naturale | Fino a 4 armi (nome, dado, critico, potenziamento; mischia a una mano, a due mani o a distanza). TxC = BAB + For (Des a distanza) + taglia + bonus; danni + For (1½ a due mani, niente a distanza) + potenziamento + Attacco Poderoso. Iterativi dal BAB. In forma selvatica non si usano. |
| C | Punti Ferita | Si inserisce la somma dei tiri dei DV (Vol. 1: tiri con ripetizione). L'app somma Cos × DV, Robustezza e PF extra (la classe preferita non si usa nel gruppo); resta il totale a mano per i personaggi già salvati. Divisione metà Ferita, metà Fatica, punto dispari ai Ferita. In forma si aggiungono Cos degli aspetti e PF di taglia (come prima). |
| D | Tracciamento | Danno: temporanei → Fatica → Ferita. Cura magica: Ferita → Fatica. Rifiatare: un dado della riserva (DV) alla volta, solo Fatica. Riposo di 8 ore: Fatica pieni, +livello Ferita (guarigione naturale), riserva, usi e slot azzerati. A Ferita 0 avviso delle Ferite gravi. |
| E | Abilità | Tutte le abilità del sistema (Vol. 1 2.5.6: senza Addestrare animali, Linguistica, Guarire, Artigianato; Conoscenze generali, proibite, ingegneria, scientifiche; Pilotare imbarcazioni e mezzi terrestri). Totale = gradi + 3 di classe (con ≥1 grado) + caratteristica (con il modificatore della forma per For e Des) + razziale della forma + taglia (Furtività, Volare) + evoluzioni (Mimetismo, Vigilanza) + talenti + varie − penalità d'armatura (doppia a Nuotare; solo se armatura o scudo restano attivi nella forma). |
| F | Velocità e bonus razziali | Velocità di Scalare, Nuotare o Volare: +8, non cumulativo con il bonus razziale della forma sulla stessa abilità (vale il più alto). Bonus razziali situazionali («in acqua», «(udito)»…) solo come nota; quelli legati a una taglia («(Minuscola)») solo a quella taglia. «+N Iniziativa» della forma ora entra nell'Iniziativa. |
| G | Abilità di classe | Dal Vol. 2 2.5.23 (Druido e Morfico) più una Professione; modificabili a mano (gli archetipi possono cambiarle). Due righe di Professione (max due professioni, una di classe). |
| H | Punti abilità | (4 + Int, min 1) × livello di classe + punti di altre classi a mano; background 2 × livello, spesi per primi sulle abilità di background. Avviso se si superano i punti o i gradi massimi (livello del personaggio). |
| I | Talenti calcolati | Nomi del Vol. 5 3.0.2: Iniziativa migliorata, Robustezza, Riflessi fulminei, Tempra possente, Volontà di ferro, Schivare, Abilità focalizzata (+3/+6), Acrobatico, Allerta, Atletico, Autosufficiente, Furtivo, Ingannevole, Intelligenza da strada, Manolesta, Persuasivo (+2/+4), Arma focalizzata (+1 TxC sull'attacco o arma scelti), Attacco naturale migliorato (mostruosi) (dado +1 passo). Altri talenti in un elenco libero. |
| J | Incantesimi (Druido) | Conosciuti e al giorno dalla tabella del tier 9 (Tabelle incantesimi del Vol. 2), bonus da Saggezza standard, CD 10 + livello + Sag, slot spesi con −/+, slot di livello superiore (½ Sag, min 1). In forma: avviso «niente componenti V/S». |
| K | Usi giornalieri | Forma selvatica 1 + ½ livello (a volontà al 20°; durata 1 min / 10 min dal 7° / 1 ora dall'11°). Mutaforma ½ livello + Sag (10 min / 1 ora dall'11°). |
| M | Non trasformato | In cima alla Scheda un selettore «Non trasformato / ultima forma» (21/12, richiesta di Massy): la scheda del personaggio non trasformato è sempre a un tocco. |
| L | Dati salvati | Stessa chiave `formeSelvatiche.v1`; campi nuovi aggiunti da `migrate()` vuoti. |

## Correzioni del 21/12 (Animali e Parassitiche 2.5.3, Vol. 1 2.5.7)
- Pilotare imbarcazioni su Saggezza; Pilotare mezzi terrestri resta su Destrezza.
- Testi allineati: «Fortitudine» → «ai TS su Tempra», «Artigianato (strutture)» → «Professione (muratore)», «Professione marinaio» → «Pilotare imbarcazioni», riparazione dell'armatura con Professione (fabbro) CD 15. Patch: sorgenti/patch_correzioni_21-12.py.

## Punti segnalati il 20/12 (risolti il 21/12)
- Bonus razziali di alcune forme con termini fuori sistema: «Fortitudine» (= TS su Tempra?) e «+4 Artigianato (strutture)» (Artigianato non esiste: Professione?). L'app li lascia solo come testo.
- Pilotare imbarcazioni / mezzi terrestri: nel Vol. 1 manca la caratteristica chiave; l'app usa Destrezza.
