<script>
	export let data = [];
	$: max = Math.max(...Array.from(data).map((r) => r.osoby));
	const f = (v) => Number(v).toLocaleString('pl-PL', { maximumFractionDigits: 1 });
</script>

<table>
	<thead>
		<tr><th>Gdzie trafia całe 102 tys. zł</th><th colspan="2">Dodatkowe osoby wracające w roku</th><th>O tyle więcej niż dziś ze wszystkich reklam</th><th>O tyle rośnie budżet tej kampanii</th></tr>
	</thead>
	<tbody>
		{#each Array.from(data) as r}
			<tr>
				<td class="n">{r.nazwa}</td>
				<td class="pas"><i style="width:{(r.osoby / max) * 100}%"></i></td>
				<td class="l" data-co="osób więcej">+{f(r.osoby)}</td>
				<td class="l" data-co="więcej ze wszystkich reklam">+{f(r.procent)}%</td>
				<td class="l" data-co="większy budżet kampanii">{r.budzet ? '+' + f(r.budzet) + '%' : 'różnie'}</td>
			</tr>
		{/each}
	</tbody>
</table>

<style>
	table{width:100%;border-collapse:collapse;margin-top:14px;font-size:15px}
	th{font-size:12px;font-weight:700;color:var(--mute);text-align:right;padding:0 0 10px 16px;vertical-align:bottom;border-bottom:2px solid var(--ink)}
	th:first-child{text-align:left;padding-left:0}
	th[colspan]{text-align:right}
	td{padding:14px 0 14px 16px;border-bottom:1px solid #e6e8f4}
	.n{padding-left:0;font-weight:700;width:30%}
	.pas{width:28%}
	i{display:block;height:12px;border-radius:6px;background:#2e325b}
	.l{text-align:right;font-weight:800;white-space:nowrap;font-variant-numeric:tabular-nums}
	@media (max-width:700px){
		thead,.pas{display:none}
		tr{display:block;padding:12px 0;border-bottom:1px solid #e6e8f4}
		td{display:flex;justify-content:space-between;gap:12px;padding:2px 0;border:0;width:auto}
		.n{width:auto}
		.l::before{content:attr(data-co);font-weight:500;color:var(--mute);font-size:13px}
	}
</style>
