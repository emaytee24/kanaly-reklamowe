---
title: Czy budżet pracuje?
hide_title: true
sidebar_position: 1
---
<script>
  import Kpi from '../components/Kpi.svelte';
  import Ranking from '../components/Ranking.svelte';
  import Kampanie from '../components/Kampanie.svelte';
  import Ludziki from '../components/Ludziki.svelte';
  import { kolory, zl } from '../components/fmt.js';
</script>

<div class="head">
  <div class="eyebrow">Reklamy aplikacji · styczeń–listopad 2026</div>
  <h1>Tanie pobranie to nie to samo co wartościowy użytkownik</h1>
  <p>Wracający to osoba, która między 2. a 7. dniem od instalacji czegoś szuka lub otwiera treść.</p>
</div>

```sql obraz
select kampania, sum(koszt)/sum(pobrania_platne) cena_pobrania, sum(wracajacy_platne)/sum(oceniani_platne) wraca,
  (sum(koszt)/sum(pobrania_platne)) / (sum(wracajacy_platne)/sum(oceniani_platne)) cena
from dane.dzienne where kampania in ('Meta, Android „Advantage”','Meta, iPhone „Advantage”') group by kampania order by cena desc
```

<Ludziki data={obraz} />

```sql miesiace
select * from (values (1,'styczeń'),(2,'luty'),(3,'marzec'),(4,'kwiecień'),(5,'maj'),(6,'czerwiec'),(7,'lipiec'),(8,'sierpień'),(9,'wrzesień'),(10,'październik'),(11,'listopad')) t(nr,nazwa)
```

```sql lista_kanalow
select distinct kanal from dane.dzienne where kanal not in ('Organic','Samsung Ads') order by kanal
```

```sql lista_kampanii
select distinct kampania from dane.dzienne where kanal not in ('Organic','Samsung Ads') and kanal like '${inputs.kanal.value}' order by kampania
```

<Dropdown name=od title="Od" data={miesiace} value=nr label=nazwa order=nr defaultValue={1} />
<Dropdown name=do title="Do" data={miesiace} value=nr label=nazwa order=nr defaultValue={11} />
<Dropdown name=telefon title="Telefon" defaultValue="%">
  <DropdownOption value="%" valueLabel="wszystkie" />
  <DropdownOption value="iOS" valueLabel="iPhone" />
  <DropdownOption value="Android" valueLabel="Android" />
</Dropdown>
<Dropdown name=kanal title="Kanał" data={lista_kanalow} value=kanal defaultValue="%">
  <DropdownOption value="%" valueLabel="wszystkie" />
</Dropdown>
<Dropdown name=kampania title="Kampania" data={lista_kampanii} value=kampania defaultValue="%">
  <DropdownOption value="%" valueLabel="wszystkie" />
</Dropdown>

```sql suma
select sum(koszt) koszt, sum(pobrania) pobrania,
  sum(koszt)/nullif(sum(pobrania_platne),0) cena_pobrania,
  sum(wracajacy_platne)/nullif(sum(oceniani_platne),0) wraca,
  (sum(koszt)/nullif(sum(pobrania_platne),0)) / nullif(sum(wracajacy_platne)/nullif(sum(oceniani_platne),0),0) cena
from dane.dzienne where month(data::date) between ${inputs.od.value} and ${inputs.do.value} and telefon like '${inputs.telefon.value}' and kanal like '${inputs.kanal.value}' and kampania like '${inputs.kampania.value}'
```

<div class="kpis">
  <Kpi hero label="Cena wracającego" value={suma[0]?.cena} format=zl digits={2} />
  <Kpi label="Wydatki" value={suma[0]?.koszt} format=zl />
  <Kpi label="Pobrania" value={suma[0]?.pobrania} note="razem z bezpłatnymi" />
  <Kpi label="Cena pobrania" value={suma[0]?.cena_pobrania} format=zl digits={2} />
  <Kpi label="Wraca" value={suma[0]?.wraca} format=pct />
</div>

```sql kanaly
select kanal, (sum(koszt)/nullif(sum(pobrania_platne),0)) / nullif(sum(wracajacy_platne)/nullif(sum(oceniani_platne),0),0) cena, round(sum(koszt)/1000)::int || ' tys. zł wydatków' opis
from dane.dzienne where month(data::date) between ${inputs.od.value} and ${inputs.do.value} and telefon like '${inputs.telefon.value}' and kanal like '${inputs.kanal.value}' and kampania like '${inputs.kampania.value}' and kanal not in ('Organic','Samsung Ads')
group by kanal having sum(oceniani_platne)>0 order by cena
```

<div class="card">
  <h3>Który kanał daje najtańszego wracającego?</h3>
  <p class="sub">Cena wracającego, od najlepszego. Samsung pominięty: test za 59 zł to za mało danych.</p>
  <Ranking data={kanaly} name=kanal value=cena note=opis />
</div>

```sql kampanie
select kanal, kampania, sum(koszt) koszt,
  sum(koszt)/nullif(sum(pobrania_platne),0) cena_pobrania,
  sum(wracajacy_platne)/nullif(sum(oceniani_platne),0) wraca,
  (sum(koszt)/nullif(sum(pobrania_platne),0)) / nullif(sum(wracajacy_platne)/nullif(sum(oceniani_platne),0),0) cena,
  case when kampania in ('Meta, iPhone „Advantage”','Meta, iPhone „szeroka”','Google, Android (instalacje)','Google, Android (koszt docelowy)') then 'Dołóż'
       when kampania='Apple, nasza marka' then 'Trzymaj'
       when kampania in ('TikTok, Android','Meta, Android „Advantage”') then 'Ogranicz' else 'Sprawdź' end decyzja
from dane.dzienne where month(data::date) between ${inputs.od.value} and ${inputs.do.value} and telefon like '${inputs.telefon.value}' and kanal like '${inputs.kanal.value}' and kampania like '${inputs.kampania.value}' and kanal not in ('Organic','Samsung Ads')
group by kanal, kampania having sum(oceniani_platne)>0 order by cena
```

<div class="card">
  <h3>Kampanie: gdzie dołożyć, a gdzie ograniczyć</h3>
  <p class="sub">*Decyzja wynika z ceny wracającego w całym roku i nie zmienia się po filtrowaniu: poniżej 10 zł dołóż, 10–20 zł sprawdź, powyżej 20 zł ogranicz. „Apple, nasza marka” trzymamy mimo 10,76 zł, bo to głównie osoby, które już nas szukają. Progi to nasza propozycja.</p>
  <Kampanie data={kampanie} />
</div>
