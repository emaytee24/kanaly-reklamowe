<script>
	import { zl, num } from './fmt.js';
	export let data = [], name = 'nazwa', value = 'wartosc', note = null, format = 'zl', digits = 2, scale = null, best = true;
	$: rows = Array.from(data ?? []);
	// scale: wspólna skala dla kilku wykresów obok siebie, żeby równe słupki znaczyły równe kwoty
	$: max = Math.max(...Array.from(scale ?? rows).map((r) => Number(r[value]) || 0), 1e-9);
</script>

<div class="rank">
	{#each rows as r, i}
		<div class="row" title={note ? r[note] : ''}>
			<div class="name">{r[name]}{#if note}<small>{r[note]}</small>{/if}</div>
			<div class="track"><div class="bar" style="width:{(100 * r[value]) / max}%;background:{best && i === 0 ? '#009a41' : '#2e325b'}"></div></div>
			<div class="val">{format === 'zl' ? zl(r[value], digits) : num(r[value], digits)}</div>
		</div>
	{:else}
		<p style="color:var(--mute)">Brak danych dla wybranych filtrów.</p>
	{/each}
</div>

<style>
	.row{display:grid;grid-template-columns:minmax(130px,220px) 1fr 90px;gap:12px;align-items:center;padding:9px 0;border-bottom:1px solid var(--line)}
	.row:last-child{border:0}
	.name{font-size:14px;font-weight:600;line-height:1.25}
	small{display:block;font-weight:400;color:var(--mute);font-size:12px}
	.track{height:14px;background:#f0f2ff;border-radius:99px;overflow:hidden}
	.bar{height:100%;border-radius:99px;transition:width .5s ease}
	.val{text-align:right;font-variant-numeric:tabular-nums;font-weight:700;font-size:14px}
</style>
