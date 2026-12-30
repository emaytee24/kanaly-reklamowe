---
title: Czy ufać liczbom?
hide_title: true
sidebar_position: 4
---
<script>
  import Kpi from '../../components/Kpi.svelte';
  import Sieci from '../../components/Sieci.svelte';
  import Przedzial from '../../components/Przedzial.svelte';
  import Kampanie from '../../components/Kampanie.svelte';
  import { kolory, zl } from '../../components/fmt.js';
</script>

<div class="head">
  <div class="eyebrow">Wiarygodność</div>
  <h1>Różnice między kanałami to nie przypadek, a panele sieci liczą więcej pobrań niż my</h1>
  <p>Ceny sprawdziliśmy 2000 razy na losowo dobranych dniach.</p>
</div>

```sql sieci
select kanal, krotnosc, replace(format('{:,}', zgloszenia_sieci::int),',',' ') || ' wg sieci, ' || replace(format('{:,}', instalacje_mmp::int),',',' ') || ' wg nas' opis
from dane.sieci where krotnosc is not null and zgloszenia_sieci>0 and instalacje_mmp>100 order by krotnosc desc
```

<div class="card">
  <h3>Na każde 10 osób, które widzimy my, TikTok zgłasza 38</h3>
  <p class="sub">Granatowe: pobrania z naszego narzędzia. Czerwone: nadwyżka z panelu sieci. Dlatego nie oceniamy kampanii z paneli sieci.</p>
  <Sieci data={sieci} />
</div>

```sql przedzial_kanaly
select kanal nazwa, "od" dolna, "do" gorna, 327 dni from dane.przedzial_kanaly where kanal not like '%minus%' order by dolna
```

<div class="card">
  <h3>Czy kanały różnią się też ceną?</h3>
  <p class="sub">Kreska pokazuje, gdzie cena wypadła w 95 na 100 losowań. Zakresy się nie stykają, więc kolejność jest pewna.</p>
  <Przedzial data={przedzial_kanaly} />
</div>

```sql przedzial
select case kampania when 'ASA_IOS_Brand' then 'Apple, nasza marka' when 'ASA_IOS_Generic' then 'Apple, hasła ogólne'
  when 'GOOG_AND_UAC_Installs' then 'Google, Android (instalacje)' when 'GOOG_AND_UAC_tCPA' then 'Google, Android (koszt docelowy)'
  when 'GOOG_IOS_UAC_Installs' then 'Google, iPhone' when 'META_AND_Advantage' then 'Meta, Android „Advantage”'
  when 'META_AND_Broad' then 'Meta, Android „szeroka”' when 'META_IOS_Advantage' then 'Meta, iPhone „Advantage”'
  when 'META_IOS_Broad' then 'Meta, iPhone „szeroka”' when 'META_IOS_Lookalike' then 'Meta, iPhone „podobni”'
  when 'TT_AND_Spark' then 'TikTok, Android' when 'TT_IOS_Spark' then 'TikTok, iPhone' else 'Samsung, test' end nazwa,
  "od" dolna, "do" gorna, dni
from dane.przedzial where kampania<>'SAM_AND_Test' order by dolna
```

<div class="card">
  <h3>Jak pewna jest cena wracającego w każdej kampanii</h3>
  <p class="sub">Im dłuższa kreska, tym mniej pewna cena.</p>
  <Przedzial data={przedzial} />
</div>

<div class="card">
  <h3>Czego te liczby nie mówią</h3>
  <ul>
    <li><b>Ostatnie 7 dni jest przycięte.</b> Instalacje od 24.11 nie miały pełnego tygodnia, więc nie liczymy u nich powrotów. Do kosztów i pobrań wchodzą normalnie.</li>
    <li><b>Grudnia nie ma w danych</b> i nie ma przychodów. „Wracający” to wyszukanie albo otwarcie treści między 24 godziną a 7 dniem.</li>
    <li><b>187 instalacji ma pusty identyfikator</b> (000000). Nie da się ich połączyć ze zdarzeniami, więc zostają w kosztach, bez oceny powrotu.</li>
    <li><b>Dane czyściliśmy:</b> usunęliśmy 29 602 kopie zdarzeń i 56 kopii zgłoszeń sieci, pominęliśmy 5 276 zdarzeń bez identyfikatora. Godziny przeliczyliśmy z UTC na czas polski.</li>
    <li><b>Atrybucja to czarna skrzynka:</b> nie znamy reguł, według których narzędzie pomiarowe przypisuje instalację do kanału.</li>
    <li><b>To nie test:</b> nie wiemy, ilu z tych ludzi przyszłoby bez reklamy.</li>
    <li><b>Android, 10–23.08:</b> dużo mniej osób przeszło ekrany powitalne, choć korzystały podobnie. Do sprawdzenia przez zespół aplikacji.</li>
  </ul>
</div>
