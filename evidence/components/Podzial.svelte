<script>
	export let data = [];
	const nazwy = {
		GOOG_AND_UAC_Installs: 'Google, Android (instalacje)',
		GOOG_AND_UAC_tCPA: 'Google, Android (koszt docelowy)',
		META_IOS_Advantage: 'Meta, iPhone „Advantage”'
	};
	const f = (v) => Number(v).toLocaleString('pl-PL');
	$: wiersze = Array.from(data);
	// po jednym kafelku na każdą ćwiartkę, w kolejności przenoszenia
	$: kroki = wiersze.flatMap((r) => Array(Number(r.cwiartki)).fill(r.kampania));
</script>

{#if wiersze.length}
<div class="card">
	<h3>Jak podzielić 102 tys. zł?</h3>
	<div class="kafle">
		{#each kroki as k, i}
			<div class="kafel" class:meta={k.startsWith('META')}>
				<span>krok {i + 1} · tydzień {2 * i + 1}–{2 * i + 2}</span>
				<b>¼</b>
				<em>{nazwy[k] ?? k}</em>
			</div>
		{/each}
	</div>
	<table>
		<thead><tr><th>Dokąd</th><th>Ile pieniędzy</th><th>O tyle rośnie budżet tej kampanii</th></tr></thead>
		<tbody>
			{#each wiersze as r}
				<tr><td>{nazwy[r.kampania] ?? r.kampania}</td><td>{f(Math.round(r.kwota_PLN / 100) / 10)} tys. zł</td><td>+{r.wzrost_budzetu_proc}%</td></tr>
			{/each}
		</tbody>
	</table>
	<p class="efekt">Efekt: <b>+{f(wiersze[0].dodatkowi_netto)}</b> wracających osób w skali roku, czyli <b>o {f(wiersze[0].proc_wiecej)}% więcej</b> ze wszystkich reklam. To szacunek.</p>
</div>
{/if}

<style>
	.kafle{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:16px 0 22px}
	.kafel{display:flex;flex-direction:column;gap:6px;padding:14px;border-radius:12px;background:#2e325b;color:#fff}
	.kafel.meta{background:#000218}
	.kafel span{font-size:12px;opacity:.8}
	.kafel b{font-size:34px;line-height:1}
	.kafel em{font-style:normal;font-weight:700;font-size:14px}
	table{width:100%;border-collapse:collapse;font-size:15px}
	th{font-size:12px;font-weight:700;color:var(--mute);text-align:right;padding-bottom:8px;border-bottom:2px solid var(--ink)}
	td{padding:12px 0;text-align:right;font-weight:800;border-bottom:1px solid #e6e8f4;font-variant-numeric:tabular-nums}
	th:first-child,td:first-child{text-align:left}
	.efekt{margin:18px 0 0;font-size:17px}
	@media (max-width:700px){.kafle{grid-template-columns:1fr 1fr}th,td{padding-left:6px}}
</style>
