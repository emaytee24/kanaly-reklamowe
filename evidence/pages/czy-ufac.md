---
title: Czy ufać liczbom?
hide_title: true
sidebar_position: 4
---
<script>
  import Kpi from '../../components/Kpi.svelte';
  import Ranking from '../../components/Ranking.svelte';
  import Sieci from '../../components/Sieci.svelte';
  import Przedzial from '../../components/Przedzial.svelte';
  import Kampanie from '../../components/Kampanie.svelte';
  import { kolory, zl } from '../../components/fmt.js';
</script>

<div class="head">
  <div class="eyebrow">Wiarygodność</div>
  <h1>Różnice między kanałami to nie przypadek, a panele sieci liczą więcej pobrań niż my</h1>
  <p>Każda z 6 par kanałów różni się odsetkiem wracających istotnie statystycznie, a ceny wracającego też się nie pokrywają (tabela niżej). To nie dowodzi, że różnicę wywołała sama reklama: kanały docierają do różnych ludzi.</p>
</div>

```sql sieci
select kanal, krotnosc, replace(format('{:,}', zgloszenia_sieci::int),',',' ') || ' wg sieci, ' || replace(format('{:,}', instalacje_mmp::int),',',' ') || ' wg nas' opis
from dane.sieci where krotnosc is not null and zgloszenia_sieci>0 and instalacje_mmp>100 order by krotnosc desc
```

```sql pary
select A || ' i ' || B nazwa, abs(roznica_pp) roznica, 'istotne' opis
from dane.testy where porownanie='kanały, cały rok' and A<>'Samsung Ads' and B<>'Samsung Ads' order by roznica desc
```

<div class="card">
  <h3>Na każde 10 osób, które widzimy my, TikTok zgłasza 38</h3>
  <p class="sub">Granatowe: pobrania z naszego narzędzia. Czerwone: nadwyżka z panelu sieci. Dlatego nie oceniamy kampanii z paneli sieci.</p>
  <Sieci data={sieci} />
</div>

<div class="card"><h3>Różnica w odsetku wracających</h3><p class="sub">W punktach procentowych. Test dwóch proporcji z poprawką Holma.</p><Ranking data={pary} value=roznica note=opis format=num digits={1} best={false} /></div>

```sql przedzial_kanaly
select kanal nazwa, "od" dolna, "do" gorna, 327 dni from dane.przedzial_kanaly where kanal not like '%minus%' order by dolna
```

<div class="card">
  <h3>Czy kanały różnią się też ceną?</h3>
  <p class="sub">95% przedział ceny wracającego. Przedziały się nie nakładają; Google jest droższy od Mety o 0,9–1,2 zł.</p>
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
  <p class="sub">95% przedział: tyle mogłaby wynosić cena przy innym układzie dni.</p>
  <Przedzial data={przedzial} />
</div>

<div class="card">
  <h3>Czego te liczby nie mówią</h3>
  <ul>
    <li>Mamy tylko 7 dni po instalacji i nie znamy przychodów, więc „wracający” zastępuje wartość klienta.</li>
    <li>Kanał przypisuje narzędzie pomiarowe, którego reguł nie znamy.</li>
    <li>Instalacji od 24.11 nie oceniamy pod kątem powrotu, bo nie minęło 7 dni.</li>
    <li>Android, 10–23.08: dużo mniej osób ukończyło pierwsze ekrany, choć potem korzystały podobnie. Do sprawdzenia przez zespół aplikacji.</li>
  </ul>
</div>
