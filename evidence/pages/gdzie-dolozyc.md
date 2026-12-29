---
title: Gdzie dołożyć?
hide_title: true
sidebar_position: 2
---
<script>
  import Kpi from '../../components/Kpi.svelte';
  import Ranking from '../../components/Ranking.svelte';
  import Kampanie from '../../components/Kampanie.svelte';
  import Podzial from '../../components/Podzial.svelte';
  import Tysiac from '../../components/Tysiac.svelte';
  import { kolory, zl } from '../../components/fmt.js';
</script>

<div class="head">
  <div class="eyebrow">Rekomendacja</div>
  <h1>Te same pieniądze, więcej ludzi wracających do aplikacji</h1>
  <p>Przenieśmy pieniądze z dwóch słabych reklam: ok. 11% więcej wracających.</p>
</div>

```sql tysiac
select case when kampania in ('TikTok, Android','Meta, Android „Advantage”') then 'Zabrać' else 'Dołożyć' end ruch, kampania,
  (sum(koszt)/sum(pobrania_platne)) / (sum(wracajacy_platne)/sum(oceniani_platne)) cena
from dane.dzienne where kampania in ('TikTok, Android','Meta, Android „Advantage”','Google, Android (instalacje)','Meta, iPhone „Advantage”')
group by 1,2 order by cena desc
```

<Tysiac data={tysiac} />

```sql platformy
select kanal || ' · ' || case telefon when 'iOS' then 'iPhone' else telefon end nazwa, kanal, (sum(koszt)/nullif(sum(pobrania_platne),0)) / nullif(sum(wracajacy_platne)/nullif(sum(oceniani_platne),0),0) cena
from dane.dzienne where kanal not in ('Organic','Samsung Ads') and telefon in ('iOS','Android')
group by kanal, telefon order by telefon, cena
```

```sql iphone
select * from ${platformy} where nazwa like '%iPhone' order by cena
```

```sql android
select * from ${platformy} where nazwa like '%Android' order by cena
```

<div class="two">
  <div class="card"><h3>iPhone</h3><p class="sub">Tu wygrywa Meta. Ta sama skala co obok.</p><Ranking data={iphone} scale={platformy} name=kanal value=cena /></div>
  <div class="card"><h3>Android</h3><p class="sub">Tu wygrywa Google, Meta jest słaba</p><Ranking data={android} scale={platformy} name=kanal value=cena /></div>
</div>

```sql podzial
select * from dane.plan order by kampania
```

<Podzial data={podzial} />

<div class="card">
  <h3>Plan na 8 tygodni</h3>
  <ol>
    <li>Co 2 tygodnie przenosić ćwierć pieniędzy słabych kampanii (dziś to ok. 17 tys. zł miesięcznie). Częściej się nie da: na to, czy ktoś wraca, czekamy 7 dni.</li>
    <li>Kroki 1 i 2 do Google na Androidzie (po jednym na kampanię), kroki 3 i 4 do Mety na iPhonie „Advantage”.</li>
    <li>Cofnąć ostatni krok, jeśli wracający w kampanii, która dostała pieniądze, kosztuje ponad 11,50 zł. W żadnym pełnym tygodniu tego roku Google ani Meta na iPhonie nie przekroczyły 11 zł.</li>
    <li>Osobno: wyłączyć reklamę części odbiorców dla „Apple, nasza marka” i TikToka na iPhonie, żeby zmierzyć jej realny wpływ.</li>
  </ol>
</div>
