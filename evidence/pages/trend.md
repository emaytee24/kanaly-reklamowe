---
title: Jak było w roku?
hide_title: true
sidebar_position: 3
---

<div class="head">
  <div class="eyebrow">Zmiany w czasie</div>
  <h1>Wydajemy 2,4 razy więcej, a wracający zdrożał tylko o 11%</h1>
  <p>Styczeń → listopad: wydatki z 51 do 120 tys. zł, cena wracającego z 10,35 do 11,45 zł (najwyżej 12,03 zł latem). Udział Google spadł z 49% do 26%, TikTok (od marca) doszedł do 20%, Meta urosła z 34% do 40%.</p>
</div>

```sql rok
select month(data::date) nr, sum(koszt) koszt, (sum(koszt)/sum(pobrania_platne)) / (sum(wracajacy_platne)/sum(oceniani_platne)) cena
from dane.dzienne where kanal not in ('Organic','Samsung Ads') group by 1 order by 1
```

<RokObraz data={rok} />

<Dropdown name=telefon_trend title="Telefon" defaultValue="%">
  <DropdownOption value="%" valueLabel="wszystkie" />
  <DropdownOption value="iOS" valueLabel="iPhone" />
  <DropdownOption value="Android" valueLabel="Android" />
</Dropdown>

```sql mies
select month(data::date) nr, kanal, (sum(koszt)/nullif(sum(pobrania_platne),0)) / nullif(sum(wracajacy_platne)/nullif(sum(oceniani_platne),0),0) cena, sum(koszt) koszt
from dane.dzienne where kanal not in ('Organic','Samsung Ads') and telefon like '${inputs.telefon_trend.value}' group by 1,2 order by 1,2
```

<script>
  import { kolory } from '../../components/fmt.js';
  import RokObraz from '../../components/RokObraz.svelte';
  const MIES = ['sty','lut','mar','kwi','maj','cze','lip','sie','wrz','paź','lis'];
  const KANALY = ['Meta Ads','Google Ads','Apple Ads','TikTok Ads'];
  const liczba = (v, d=0) => v == null ? '–' : Number(v).toLocaleString('pl-PL', {minimumFractionDigits:d, maximumFractionDigits:d});
  const seria = (rows, k, pole) => MIES.map((_, i) => Array.from(rows).find(r => r.kanal === k && r.nr === i+1)?.[pole] ?? null);
  const baza = (d) => ({
    animation: false,
    textStyle: {fontFamily: 'Manrope'},
    grid: {left: 8, right: 16, top: 48, bottom: 4, containLabel: true},
    legend: {top: 4, left: 0, icon: 'circle'},
    tooltip: {trigger: 'axis', valueFormatter: v => liczba(v, d) + ' zł'},
    xAxis: {type: 'category', data: MIES, axisTick: {show: false}},
    yAxis: {type: 'value', splitLine: {lineStyle: {color: '#e6e8f5'}}, axisLabel: {formatter: v => liczba(v) + ' zł'}}
  });
  $: linie = {...baza(2), series: KANALY.map(k => ({name: k, type: 'line', data: seria(mies, k, 'cena'), color: kolory[k], lineStyle: {width: 3}, symbol: 'circle', symbolSize: 8}))};
  $: slupki = {...baza(0), series: KANALY.map(k => ({name: k, type: 'bar', stack: 'w', barWidth: 26, data: seria(mies, k, 'koszt'), color: kolory[k], itemStyle: {borderColor: '#fff', borderWidth: 1, borderRadius: 3}}))};
</script>

<div class="card">
  <h3>Cena wracającego miesiąc po miesiącu</h3>
  <p class="sub">Im niżej, tym lepiej.</p>
  <ECharts config={linie} />
</div>

<div class="card">
  <h3>Ile wydawaliśmy</h3>
  <p class="sub">Wydatki na reklamy według kanału.</p>
  <ECharts config={slupki} />
</div>
