---
title: Gdzie dołożyć?
hide_title: true
sidebar_position: 2
---
<script>
  import Kpi from '../../components/Kpi.svelte';
  import Ranking from '../../components/Ranking.svelte';
  import Kampanie from '../../components/Kampanie.svelte';
  import Tysiac from '../../components/Tysiac.svelte';
  import { kolory, zl } from '../../components/fmt.js';
</script>

<div class="head">
  <div class="eyebrow">Rekomendacja</div>
  <h1>Te same pieniądze, więcej ludzi wracających do aplikacji</h1>
  <p>Dwie reklamy na Androidzie (TikTok i Meta „Advantage”) ściągają głównie osoby, które nie wracają. W tym roku wydaliśmy na nie 102 tys. zł, czyli 13 zł z każdych 100 (w samym listopadzie 17 tys. zł). Gdyby te pieniądze poszły na lepsze reklamy, z reklam wracałoby o 7–13% więcej osób. To nasze wyliczenie, nie gwarancja.</p>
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

```sql scenariusz
select case dokad when 'GOOG_AND_UAC_Installs' then 'Google, Android (instalacje)' when 'GOOG_AND_UAC_tCPA' then 'Google, Android (koszt docelowy)'
  when 'META_IOS_Advantage' then 'Meta, iPhone „Advantage”' when 'META_IOS_Broad' then 'Meta, iPhone „szeroka”' else 'Po równo na te cztery' end nazwa,
  dodatkowi_netto,
  '+' || replace(proc_wiecej::varchar,'.',',') || '% więcej wracających' || coalesce(' · budżet kampanii +' || wzrost_budzetu_proc::int || '%','') opis
from dane.scenariusz order by dodatkowi_netto desc
```

<div class="card">
  <h3>Dokąd przenieść 102 tys. zł?</h3>
  <p class="sub">Ile osób więcej wróciłoby w ciągu roku (już po odjęciu tych, których stracimy, wyłączając słabe reklamy). Liczymy ostrożnie, bo przy większych wydatkach reklama drożeje. Dobre reklamy dostałyby tu dużo więcej pieniędzy niż dotąd, więc traktuj to jako przybliżenie.</p>
  <Ranking data={scenariusz} value=dodatkowi_netto note=opis format=num digits={0} />
</div>

<div class="card">
  <h3>Plan na 4 tygodnie</h3>
  <ol>
    <li>Co tydzień przenosić ćwierć budżetu dwóch słabych kampanii: najpierw do Google na Androidzie, potem do Mety na iPhonie. Na papierze Meta na iPhonie daje więcej, ale pieniądze z Androida najbezpieczniej zostawić przy tych samych telefonach: nie wiemy, ilu nowych właścicieli iPhonów da się jeszcze dotrzeć.</li>
    <li>Zatrzymać przesuwanie, jeśli cena wracającego w kampanii przyjmującej przekroczy 13 zł (nasza propozycja hamulca: kilkanaście procent powyżej dzisiejszej średniej 11,43 zł).</li>
    <li>Wyłączyć reklamę części odbiorców dla „Apple, nasza marka” i TikToka, żeby zmierzyć jej realny wpływ.</li>
  </ol>
</div>
