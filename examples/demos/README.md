# Try GPX Toys with two fictional tracks

[Connect an assistant](../../clients/README.md) and pick a GPX sample. Download the raw GPX file and attach it only in a client that supports files. Allow the assistant to send the chosen sample to GPX Toys. The server accepts only inline file contents. Keep local paths and GitHub URLs out of the request. The examples describe invented places and activities. Never use them for navigation.

## Which departure leaves daylight?

[Download Monte Luma](monte-luma.gpx) · 289 points · 15.85 km · 850 m ascent

Use `gpx_daylight` for the two departures on 14 and 15 March 2026. A four-hour trip from Saturday at 09:00 UTC ends at 13:00, before sunset. Sunday's 14:00 start ends at 18:00, after sunset. This checks the timing with no weather service.

For a new forecast choose dates within the provider's forecast window. Get permission before any external request. Compare arrival weather at the ridge using `gpx_compare_departures`. Keep dated satellite observations from `gpx_snow_cover` separate from predictions. Treat a gap in `gpx_mobile_coverage` tests as unknown. Do not infer safety from a clear forecast or a signal measurement.

## Can you explain all three anomalies?

[Download Porta Nova](porta-nova.gpx) · 1,201 points · 42.195 km

Ask for `gpx_forensic` on the original sample before any repair. Compare its zero-based point indices with these observations.

| Points | Observation | One plausible explanation |
|---|---|---|
| 221–222 | The gap lasts 300 seconds. Most samples are 12 seconds apart. | Recording paused |
| 614–616 | A detour adds 743 metres in four seconds. | A misplaced GPS fix |
| 986–987 | Points 36 metres apart have the same timestamp. | Export rounding |

Each finding is a lead to investigate. The file alone cannot establish intent.

## Turn the ridge into a race story

Use [Monte Luma](monte-luma.gpx) with `gpx_poster` and `gpx_video`. Select the dark theme and the flyover camera. Save a separate copy of each result. A client that truncates the file or cannot save binary data should direct the user to the [poster editor](https://gpx.toys/gpx-poster) or the [video editor](https://gpx.toys/gpx-to-video). Creating a public link is a separate choice.

[Download the 8-second silent flyover](flyover.mp4) · [Download the portrait poster](race-poster.png)

<img src="race-poster.png" alt="Monte Luma race poster with a coral route line on a dark background" width="300">

These previews use the fictional course. The relief is synthetic and the composition can vary with the renderer.

## Prompts in six languages

<details>
<summary>English</summary>

**Compare two hiking days**

> Use GPX Toys to compare Saturday at 09:00 and Sunday at 14:00 UTC for a four-hour hike on this GPX. Confirm the dates. Ask before sharing the route area with providers. Compare weather on arrival, daylight, observed snow and nearby mobile tests. Flag any gaps.

**Investigate a marathon recording**

> Use GPX Toys to inspect this GPX for possible edits. Keep the original unchanged. Show anomalies in timestamps and GPS positions with their point indices. Give plausible recording causes and explain the limits of the evidence. Avoid conclusions about authenticity or intent.

**Turn a race into a route story**

> Use GPX Toys to make a dark poster and a short silent flyover from this GPX. Give me downloadable files. Flag private locations and ask me before creating a share link. Don’t publish anything.

</details>

<details>
<summary>Deutsch</summary>

**Zwei Wandertage vergleichen**

> Vergleiche mit GPX Toys für diese vierstündige Wanderung die Starts am Samstag um 09:00 und am Sonntag um 14:00 UTC. Bestätige die Daten. Frag mich, bevor du das Gebiet mit Datenanbietern teilst. Vergleiche Wetter bei Ankunft, Tageslicht, beobachtete Schneedecke und Mobilfunkmessungen in der Nähe. Zeig mir Datenlücken.

**Eine Marathonaufzeichnung prüfen**

> Prüfe diese GPX-Datei mit GPX Toys auf mögliche Bearbeitungen. Lass das Original unverändert. Zeige Auffälligkeiten bei Zeitstempeln und GPS-Positionen mit den Punktindizes. Erkläre mögliche Ursachen bei der Aufzeichnung und die Grenzen der Aussagekraft. Ziehe keine Schlüsse über Echtheit oder Absicht.

**Dein Rennen als Film und Poster**

> Erstelle mit GPX Toys aus dieser GPX-Datei ein dunkles Poster und einen kurzen stummen Überflug. Gib mir die Dateien zum Download. Weise auf private Orte hin und frage mich, bevor du einen Link zum Teilen erstellst. Veröffentliche nichts.

</details>

<details>
<summary>Français</summary>

**Comparer deux jours de randonnée**

> Avec GPX Toys, compare deux départs pour cette randonnée de quatre heures, samedi à 09:00 et dimanche à 14:00 UTC. Confirme les dates. Demande mon accord avant de communiquer la zone à des fournisseurs. Compare la météo à l’arrivée, la lumière du jour, la neige observée et les mesures de réseau proches. Signale les données manquantes.

**Examiner la trace d’un marathon**

> Avec GPX Toys, examine ce GPX pour repérer d’éventuelles modifications. Garde l’original intact. Montre les anomalies d’horodatage et de position GPS avec les indices des points. Explique les causes possibles à l’enregistrement et les limites des observations. Ne conclus rien sur l’authenticité ou l’intention.

**Raconter une course en images**

> Avec GPX Toys, crée une affiche sombre et un court survol sans son à partir de ce GPX. Donne-moi les fichiers à télécharger. Signale les lieux privés et demande mon accord avant de créer un lien de partage. Ne publie rien.

</details>

<details>
<summary>Español</summary>

**Comparar dos días de senderismo**

> Usa GPX Toys para comparar dos salidas en esta ruta de cuatro horas, el sábado a las 09:00 y el domingo a las 14:00 UTC. Confirma las fechas. Pide permiso antes de compartir la zona con proveedores. Compara el tiempo a la llegada, la luz diurna, la nieve observada y las mediciones de cobertura cercanas. Indica qué datos faltan.

**Investigar el registro de un maratón**

> Usa GPX Toys para buscar posibles ediciones en este GPX. Conserva el original. Muestra las anomalías de tiempo y posición GPS con sus índices. Explica las posibles causas durante la grabación y los límites de las pruebas. Evita conclusiones sobre autenticidad o intención.

**Contar una carrera en imágenes**

> Usa GPX Toys para crear un póster oscuro y un vuelo corto sin sonido a partir de este GPX. Dame los archivos para descargar. Señala posibles lugares privados y pídeme permiso antes de generar un enlace para compartir. No publiques nada.

</details>

<details>
<summary>Italiano</summary>

**Confronta due giorni di escursione**

> Usa GPX Toys per confrontare due partenze per questa escursione di quattro ore, sabato alle 09:00 e domenica alle 14:00 UTC. Conferma le date. Chiedi il permesso prima di condividere la zona con i fornitori. Confronta meteo all’arrivo, luce diurna, neve osservata e misurazioni della rete mobile nelle vicinanze. Segnala i dati mancanti.

**Esamina la traccia di una maratona**

> Usa GPX Toys per esaminare questo GPX e cercare possibili modifiche. Conserva l’originale. Mostra le anomalie di orario e posizione GPS con gli indici dei punti. Spiega le possibili cause in fase di registrazione e i limiti delle osservazioni. Evita conclusioni sull’autenticità o le intenzioni.

**Racconta la tua gara per immagini**

> Usa GPX Toys per creare un poster scuro e un breve sorvolo senza audio da questo GPX. Dammi i file da scaricare. Segnala i luoghi privati e chiedimi il permesso prima di creare un link di condivisione. Non pubblicare nulla.

</details>

<details>
<summary>Română</summary>

**Compară două zile de drumeție**

> Folosește GPX Toys pentru a compara plecarea sâmbătă la 09:00 cu cea de duminică la 14:00 UTC pentru o drumeție de patru ore pe acest traseu GPX. Confirmă datele. Cere-mi acordul înainte să comunici zona furnizorilor. Compară vremea la sosire, lumina zilei, zăpada observată și măsurătorile de semnal mobil din apropiere. Arată ce date lipsesc.

**Examinează înregistrarea unui maraton**

> Folosește GPX Toys pentru a verifica dacă acest GPX prezintă urme de editare. Păstrează originalul intact. Arată anomaliile de timp și de poziție GPS cu indicii punctelor. Explică posibilele cauze din timpul înregistrării și limitele observațiilor. Evită concluziile despre autenticitate sau intenție.

**Spune povestea cursei în imagini**

> Folosește GPX Toys pentru a crea din acest GPX un afiș pe fond închis și un scurt survol fără sunet. Dă-mi fișierele pentru descărcare. Semnalează locurile private și cere-mi acordul înainte de a crea un link de distribuire. Nu publica nimic.

</details>
