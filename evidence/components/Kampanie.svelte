<script>
	import { zl, pct, kolory } from './fmt.js';
	export let data = [];
	$: rows = Array.from(data ?? []);
	$: max = Math.max(...rows.map((r) => Number(r.cena) || 0), 1);
	const styl = { 'Dołóż': '#0a7d4b;background:#e2f6ec', 'Trzymaj': '#1d5fb8;background:#e6f0fd', 'Sprawdź': '#8a5a00;background:#fdf1d8', 'Ogranicz': '#b3261e;background:#fce8e6' };
</script>

<div class="wrap">
	<table>
		<thead><tr><th>Kampania</th><th>Cena wracającego</th><th class="r">Wydatki</th><th class="r">Cena pobrania</th><th class="r">Wraca</th><th class="r">Decyzja*</th></tr></thead>
		<tbody>
			{#each rows as r}
				<tr>
					<td><span class="dot" style="background:{kolory[r.kanal]}"></span>{r.kampania}</td>
					<td><div class="barcell"><div class="track"><div class="bar" style="width:{(100 * r.cena) / max}%;background:{kolory[r.kanal]}"></div></div><b>{zl(r.cena, 2)}</b></div></td>
					<td class="r">{zl(r.koszt)}</td>
					<td class="r">{zl(r.cena_pobrania, 2)}</td>
					<td class="r">{pct(r.wraca, 0)}</td>
					<td class="r"><span class="chip" style="color:{styl[r.decyzja]}">{r.decyzja}</span></td>
				</tr>
			{/each}
		</tbody>
	</table>
</div>

<style>
	.wrap{overflow-x:auto}
	table{width:100%;border-collapse:collapse;font-size:14px;margin:0}
	th{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--mute);text-align:left;padding:8px 10px;border-bottom:1px solid var(--line)}
	td{padding:11px 10px;border-bottom:1px solid #f0f1f4;white-space:nowrap;font-variant-numeric:tabular-nums}
	tbody tr:hover{background:#f7f9ff}
	.r{text-align:right}
	.dot{display:inline-block;width:8px;height:8px;border-radius:99px;margin-right:8px}
	.barcell{display:flex;gap:10px;align-items:center;min-width:220px}
	.track{flex:1;height:10px;background:#f1f2f6;border-radius:99px;overflow:hidden}
	.bar{height:100%;border-radius:99px}
	.chip{padding:4px 10px;border-radius:99px;font-size:12px;font-weight:700}
</style>
