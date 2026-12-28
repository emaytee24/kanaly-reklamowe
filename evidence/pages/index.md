---
title: Czy budżet pracuje?
hide_title: true
sidebar_position: 1
---
<script>
  import Kpi from '../components/Kpi.svelte';
  import Ranking from '../components/Ranking.svelte';
  import Kampanie from '../components/Kampanie.svelte';
  import { kolory, zl } from '../components/fmt.js';
</script>

<div class="hero">
  <div class="eyebrow">Reklamy aplikacji · styczeń–listopad 2026</div>
  <h1>Tanie pobranie to nie to samo co wartościowy użytkownik</h1>
  <p>Liczy się cena wracającego: ile płacimy za osobę, która między 2. a 7. dniem od instalacji czegoś szuka lub otwiera treść. Im niżej, tym lepiej.</p>
</div>

```sql miesiace
select * from (values (1,'styczeń'),(2,'luty'),(3,'marzec'),(4,'kwiecień'),(5,'maj'),(6,'czerwiec'),(7,'lipiec'),(8,'sierpień'),(9,'wrzesień'),(10,'październik'),(11,'listopad')) t(nr,nazwa)
```

<Dropdown name=od title="Od" data={miesiace} value=nr label=nazwa order=nr defaultValue={1} />
<Dropdown name=do title="Do" data={miesiace} value=nr label=nazwa order=nr defaultValue={11} />
<Dropdown name=telefon title="Telefon" defaultValue="%">
  <DropdownOption value="%" valueLabel="wszystkie" />
  <DropdownOption value="iOS" valueLabel="iPhone" />
  <DropdownOption value="Android" valueLabel="Android" />
</Dropdown>

```sql suma
select sum(koszt) koszt, sum(pobrania) pobrania,
  sum(koszt)/nullif(sum(pobrania_platne),0) cena_pobrania,
  sum(wracajacy_platne)/nullif(sum(oceniani_platne),0) wraca,
  (sum(koszt)/nullif(sum(pobrania_platne),0)) / nullif(sum(wracajacy_platne)/nullif(sum(oceniani_platne),0),0) cena
from dane.dzienne where month(data::date) between ${inputs.od.value} and ${inputs.do.value} and telefon like '${inputs.telefon.value}'
```

<div class="kpis">
  <Kpi hero label="Cena wracającego" value={suma[0]?.cena} format=zl digits={2} note="najważniejsza liczba" />
  <Kpi label="Wydatki" value={suma[0]?.koszt} format=zl note="wszystkie reklamy" />
  <Kpi label="Pobrania" value={suma[0]?.pobrania} note="razem z tymi bez reklamy" />
  <Kpi label="Cena pobrania" value={suma[0]?.cena_pobrania} format=zl digits={2} note="tylko płatne" />
  <Kpi label="Wraca" value={suma[0]?.wraca} format=pct note="z płatnych pobrań" />
</div>

```sql kanaly
select kanal, (sum(koszt)/nullif(sum(pobrania_platne),0)) / nullif(sum(wracajacy_platne)/nullif(sum(oceniani_platne),0),0) cena, round(sum(koszt)/1000)::int || ' tys. zł wydatków' opis
from dane.dzienne where month(data::date) between ${inputs.od.value} and ${inputs.do.value} and telefon like '${inputs.telefon.value}' and kanal not in ('Organic','Samsung Ads')
group by kanal having sum(oceniani_platne)>0 order by cena
```

<div class="card">
  <h3>Który kanał daje najtańszego wracającego?</h3>
  <p class="sub">Cena wracającego, od najlepszego. Samsung pominięty: test za 59 zł to za mało danych.</p>
  <Ranking data={kanaly} name=kanal value=cena note=opis colorBy=kanal />
</div>

```sql kampanie
select kanal, kampania, sum(koszt) koszt,
  sum(koszt)/nullif(sum(pobrania_platne),0) cena_pobrania,
  sum(wracajacy_platne)/nullif(sum(oceniani_platne),0) wraca,
  (sum(koszt)/nullif(sum(pobrania_platne),0)) / nullif(sum(wracajacy_platne)/nullif(sum(oceniani_platne),0),0) cena,
  case when kampania in ('Meta, iPhone „Advantage”','Meta, iPhone „szeroka”','Google, Android (instalacje)','Google, Android (koszt docelowy)') then 'Dołóż'
       when kampania='Apple, nasza marka' then 'Trzymaj'
       when kampania in ('TikTok, Android','Meta, Android „Advantage”') then 'Ogranicz' else 'Sprawdź' end decyzja
from dane.dzienne where month(data::date) between ${inputs.od.value} and ${inputs.do.value} and telefon like '${inputs.telefon.value}' and kanal not in ('Organic','Samsung Ads')
group by kanal, kampania having sum(oceniani_platne)>0 order by cena
```

<div class="card">
  <h3>Kampanie: gdzie dołożyć, a gdzie ograniczyć</h3>
  <p class="sub">*Decyzja wynika z całego roku i nie zmienia się po filtrowaniu.</p>
  <Kampanie data={kampanie} />
</div>
