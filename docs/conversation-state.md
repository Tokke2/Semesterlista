# Samtalsräknare och idéhistorik

Räknare: 4 av 10 användarmeddelanden sedan regeln infördes. Vid 10: skriv tio nya förslag i chatten och återställ räknaren. Detta är manuell agentbokföring, inte en automatisk chattjänst.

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
- Denna tur: responsiva två-/enkolumnskort för inställningar/färgförklaring i Semesterlista/Fordon och hyresgästkort i Hyra; ökade kontrollerade mellanrum, utan ändrad PDF eller datahantering.

## 25 nya produktidéer i chatten 2026-11-02 (hypoteser, ej marknadsverifierade)
1. Flerstegsflöde för semesterbeslut med separata beslutsroller.
2. Tidsbegränsad delegering av semesterbeslut under frånvaro.
3. Väntelista för nekade datum med fråga när en plats öppnas, utan automatisk tilldelning.
4. Semestersaldobok med intjänande, sparade dagar och utgångsdatum.
5. Ledighet i timmar/halvdagar med tydlig minsta tidsenhet.
6. Återkalla godkänd ledighet och återför saldo med spårbar beslutshistorik.
7. Rangordna flera alternativa datum i en ansökan.
8. Versionshantera semesterregler per kalenderår och behåll historiska beslut.
9. Översikt över väntetid för obesvarade ansökningar utan att rangordna personer.
10. Bekräftelse från medarbetare att den publicerade semesterplanen har mottagits.
11. Återkallelig iCalendar-prenumeration med endast godkända personliga ledighetsdatum.
12. Läs in externa kalenderblock som skrivskyddade upptagna tider.
13. Organisationsspecifika stängningsdagar som visas tydligt men inte klassas som officiella helgdagar.
14. Versionshistorik för kvartalsbrev med utkast och godkänd slutversion.
15. Kontrollera brevets platshållare med provdata före utskick.
16. Skapa språkvariant per hyresgäst utifrån uttryckligt språkval.
17. Status per mottagare: förberett, skickat, levererat, studsade eller okänt.
18. Skicka om endast de mottagare vars utskick misslyckades efter användarens godkännande.
19. Spara adressändringar med giltighetsdatum så rätt adress används för varje kvartal.
20. Skapa separata adressetiketter för ett valt kvartalsutskick.
21. Historik över hyresbelopp och ikraftträdandedatum utan att skapa fakturor.
22. Jämföra planerad och faktisk hämt-/lämningstid med kort förseningsorsak.
23. Markera körning som genomförd, avbokad eller passagerare uteblev, utan faktureringsflöde.
24. Bekräftelselogg för förare efter ändring av hämtadress eller avgångstid.
25. Aggregerad körtidsöversikt per återkommande rutt för bättre framtida tidsplanering.
