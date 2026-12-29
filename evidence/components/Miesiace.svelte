<script>
	export let data = [];
	const KANALY = ['Meta Ads', 'Google Ads', 'Apple Ads', 'TikTok Ads'];
	const MIES = ['sty', 'lut', 'mar', 'kwi', 'maj', 'cze', 'lip', 'sie', 'wrz', 'paź', 'lis'];
	const zl = (v) => v.toLocaleString('pl-PL', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
	let szer = 900;
	const WYS = 165;

	$: rows = Array.from(data);
	$: pasy = KANALY.map((k) => {
		const p = rows
			.filter((r) => r.kanal === k && r.cena != null)
			.map((r) => ({ i: r.nr - 1, v: Number(r.cena) }));
		if (!p.length) return null;
		const min = Math.min(...p.map((d) => d.v));
		const max = Math.max(...p.map((d) => d.v));
		return { k, p, min, max };
	}).filter(Boolean);
	// wszystkie pasy mają tę samą liczbę złotych na wysokość, więc wahania można porównywać
	$: zakres = Math.max(2, ...pasy.map((s) => (s.max - s.min) * 1.1));

	$: x = (i) => 24 + (i * (szer - 48)) / 10;
	$: y = (s, v) => 28 + ((( s.min + s.max) / 2 + zakres / 2 - v) / zakres) * (WYS - 40);
	// na wąskim ekranie podpisujemy tylko pierwszy, ostatni, najniższy i najwyższy punkt
	const widac = (s, d, n, waski) => !waski || n === 0 || n === s.p.length - 1 || d.v === s.min || d.v === s.max;
</script>

<div bind:clientWidth={szer}>
	{#each pasy as s}
		<div class="pas">
			<div class="glowa">
				<b>{s.k}</b>
				<span>od {zl(s.min)} do {zl(s.max)} zł</span>
			</div>
			<svg width="100%" height={WYS} role="img" aria-label="{s.k}: cena wracającego od {zl(s.min)} do {zl(s.max)} zł">
				<polyline points={s.p.map((d) => `${x(d.i)},${y(s, d.v)}`).join(' ')} />
				{#each s.p as d, n}
					<circle cx={x(d.i)} cy={y(s, d.v)} r="4.5" />
					{#if widac(s, d, n, szer < 600)}
						<text x={x(d.i)} y={y(s, d.v) - 11}>{zl(d.v)}</text>
					{/if}
				{/each}
			</svg>
		</div>
	{/each}
	<svg width="100%" height="20" aria-hidden="true">
		{#each MIES as m, i}<text class="os" x={x(i)} y="14">{m}</text>{/each}
	</svg>
</div>

<style>
	.pas{border-top:1px solid #e6e8f4;padding-top:12px}
	.glowa{display:flex;gap:12px;align-items:baseline}
	.glowa b{font-family:'Sofia Sans Extra Condensed',sans-serif;font-size:24px;text-transform:uppercase}
	.glowa span{font-size:13px;color:var(--mute)}
	svg{display:block;overflow:visible}
	polyline{fill:none;stroke:#000218;stroke-width:3;stroke-linejoin:round}
	circle{fill:#000218}
	text{text-anchor:middle;font-size:12px;font-weight:700;fill:#000218;paint-order:stroke;stroke:#fff;stroke-width:4px}
	text.os{font-weight:500;fill:var(--mute);stroke:none}
</style>
