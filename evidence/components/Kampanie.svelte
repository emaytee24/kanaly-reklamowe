<script>
	import { zl, pct, kolory } from './fmt.js';
	export let data = [];
	$: rows = Array.from(data ?? []);
	$: max = Math.max(...rows.map((r) => Number(r.cena) || 0), 1);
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
					<td class="r"><span class="chip {r.decyzja}">{r.decyzja}</span></td>
				</tr>
			{/each}
		</tbody>
	</table>
</div>

<style>
	.wrap{overflow-x:auto}
	table{width:100%;border-collapse:collapse;font-size:14px;margin:0}
	th{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--mute);text-align:left;padding:8px 10px;border-bottom:1px solid var(--line)}
	td{padding:11px 10px;border-bottom:1px solid var(--line);white-space:nowrap;font-variant-numeric:tabular-nums}
	tbody tr:hover{background:#f8f9ff}
	.r{text-align:right}
	.dot{display:inline-block;width:8px;height:8px;border-radius:99px;margin-right:8px}
	.barcell{display:flex;gap:10px;align-items:center;min-width:220px}
	.track{flex:1;height:10px;background:#f0f2ff;border-radius:99px;overflow:hidden}
	.bar{height:100%;border-radius:99px}
	.chip{padding:4px 10px;border-radius:99px;font-size:12px;font-weight:700}
	.Dołóż{color:#00702d;background:#dcf8e6}
	.Trzymaj{color:#1f6f6f;background:#e2f4f4}
	.Sprawdź{color:#8a5a00;background:#fdf1d8}
	.Ogranicz{color:#c00032;background:#ffe3ea}
</style>
