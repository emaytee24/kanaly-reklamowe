<script>
	import { zl, num } from './fmt.js';
	export let data = [];
	$: rows = Array.from(data ?? []);
	$: max = Math.ceil(Math.max(...rows.map((r) => Number(r.gorna) || 0), 1) / 10) * 10;
	$: ticks = Array.from({ length: max / 10 + 1 }, (_, i) => i * 10);
</script>

{#each rows as r}
	<div class="row" title="{r.nazwa}: {num(r.dolna, 2)} – {num(r.gorna, 2)} zł, {r.dni} dni">
		<div class="name">{r.nazwa}</div>
		<div class="plot">
			{#each ticks as t}<i style="left:{(100 * t) / max}%"></i>{/each}
			<span style="left:{(100 * r.dolna) / max}%;width:{(100 * (r.gorna - r.dolna)) / max}%"></span>
		</div>
		<div class="val">{num(r.dolna, 2)} – {zl(r.gorna, 2)}</div>
	</div>
{/each}
<div class="row axis"><div></div><div class="plot">{#each ticks as t}<b style="left:{(100 * t) / max}%">{t} zł</b>{/each}</div><div></div></div>

<style>
	.row{display:grid;grid-template-columns:minmax(130px,230px) 1fr 140px;gap:14px;align-items:center;min-height:34px}
	.name{font-size:14px;font-weight:600}
	.plot{position:relative;height:34px}
	i{position:absolute;top:0;bottom:0;width:1px;background:var(--line)}
	span{position:absolute;top:11px;height:12px;min-width:10px;border-radius:99px;background:#2e325b;box-shadow:0 0 0 2px #fff}
	.val{text-align:right;font-size:13px;font-variant-numeric:tabular-nums}
	.axis{min-height:20px}.axis .plot{height:20px}
	b{position:absolute;transform:translateX(-50%);font-size:11px;font-weight:400;color:var(--mute);white-space:nowrap}
</style>
