# Samtalsräknare och idéhistorik

Räknare: 3 av 10 användarmeddelanden sedan regeln infördes. Vid 10: skriv tio nya förslag i chatten och återställ räknaren. Detta är manuell agentbokföring, inte en automatisk chattjänst.

Tidigare listor: FORSLAG.md, FORSLAG-NYA.md.

## Lista vid införandet av regeln (25 hypoteser, ej implementerade)
1. Bemanningsgolv per veckodag
2. Överlappskarta för kritiska kompetenser
3. Rättviseöversikt för populära semesterveckor
4. Vad-händer-om-planering utan att ändra originalet
5. Förklaring till varje bemanningsvarning
6. Täckningsförslag med manuellt godkännande
7. Återgångsöversikt efter längre ledighet
8. Datakvalitetskontroll för dubbla personer
9. Tillfälligt datumstopp för godkänd plan
10. Jämförelse mellan två planeringsscenarier
11. Fordonens serviceblockering i körplanen
12. Varning för orimligt kort vändtid mellan körningar
13. Kapacitetskontroll för passagerare och bagage
14. Tillgänglighetskrav per körning
15. Checklista för överlämning av fordon
16. Kontroll av överlappande fordonsbokningar
17. Planerad reservbil vid fordonsbortfall
18. Hyresperioders glappöversikt
19. Avvikelselista för saknade betalningsmarkeringar
20. Förhandskontroll av mottagarlista före kvartalsutskick
21. Torrkörning av dataimport med radvisa fel
22. Ångra senaste dataimport som en hel operation
23. Återställningsövning från säkerhetskopia i isolerad testmapp
24. Dataportabilitetsrapport över vad som kan exporteras
25. Personuppgiftsinventering med valbar gallringsöversikt

## Status 2026-11-02
- Aktuell kanonisk arbetsbranch är `arena/320ac526-semesterlista`; fjärrkontrollen visar fyra refs totalt (`main`, aktuell branch och två andra Arena-brancher). Ingen branch har raderats; byte från `main` som standard nekades tidigare med 403. Fortsätt endast på aktuell branch och rapportera begränsningen.
- Loggkravet för högst tre aktiva apploggfiler implementeras i denna ändring. Fellogg som automatiskt tar bort lösta fel kräver fortfarande verifierade per-fel-ID/återhämtningshändelser.

## 25 nya produktidéer i chatten 2026-11-02 (hypoteser, ej marknadsverifierade)
1. Kölista för semesterönskemål med avisering när ett datum blir ledigt.
2. Tillfällig delegering av godkännanderätt med start- och slutdatum.
3. Individuell balansbok för intjänade, sparade och förfallande semesterdagar.
4. Stöd för halvdagar och ledighet i timmar med tydlig saldoavrundning.
5. Integritetsskyddad teamkalender där namn kan visas som initialer.
6. Export av personlig frånvaro som valbar, skrivskyddad iCalendar-prenumeration.
7. Separat PDF-exportprofil som maskerar personnamn vid extern delning.
8. Ändringssammanfattning som visar exakt vilka rader och dagar en redigering påverkar.
9. Granskningshistorik med vem, när och vilket fält som ändrades.
10. Bekräftelsekvitto med referensnummer för varje inskickad ledighetsbegäran.
11. Återkommande mallar för årsplaner som kan förhandsgranskas innan de används.
12. Sparade importmallar för kolumnmappning från olika kalkylbladsformat.
13. Valideringslista som länkar varje datafel direkt till raden och fältet som behöver ändras.
14. Mönsterförslag från tidigare årsplaner, alltid som förslag och utan automatisk publicering.
15. Ändringslogg för lokala helgdags- och arbetsdagsundantag.
16. Tangentbordsnavigeringsläge med synlig fokusmarkering och kontroll av tabbordning.
17. Automatisk kontrastkontroll för valda färger i skärmvy och utskrift.
18. Sparade layoutinställningar per skärmstorlek och DPI utan att ändra datainnehåll.
19. Ink-saver-export med tunna ramar och valbar svartvit förhandsgranskning.
20. Förändringsfrysning med tidsfönster och tydlig varning före massredigering.
21. Körblad för förare med stoppordning, tidsfönster och utskrivbara passageraranteckningar.
22. Digital fordonsretur med mätarställning, laddningsnivå och avvikelsenotering.
23. Servicekostnads- och stilleståndsöversikt per fordon utan automatisk bokningsändring.
24. Kvartalsutskickets leveransstatus med kö för misslyckade eller studsade meddelanden.
25. Kontaktpreferenser och tysta tider för påminnelser, med separat samtycke per kanal.
