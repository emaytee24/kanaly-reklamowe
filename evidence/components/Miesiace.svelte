<script>
	import { kolory } from './fmt.js';
	export let data = [];
	const KANALY = ['Meta Ads', 'Google Ads', 'Apple Ads', 'TikTok Ads'];
	const MIES = ['sty', 'lut', 'mar', 'kwi', 'maj', 'cze', 'lip', 'sie', 'wrz', 'paź', 'lis'];
	const zl = (v) => v.toLocaleString('pl-PL', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
	let szer = 900;
	let mies = null; // miesiąc pod kursorem
	const LEWO = 46, GORA = 14, PRZERWA = 34, POLE = 520;
	$: prawo = szer < 600 ? 92 : 120;

	$: serie = KANALY.map((k) => ({
		k,
		p: Array.from(data)
			.filter((r) => r.kanal === k && r.cena != null)
			.map((r) => ({ i: r.nr - 1, v: Number(r.cena) }))
	})).filter((s) => s.p.length);

	// Skala: fragmenty bez danych wycinamy (przerwa), a 1 zł ma wszędzie tę samą wysokość.
	function skala(serie) {
		if (!serie.length) return { pasy: [], wys: 0, y: () => 0 };
		// przedział każdej linii; łączymy bliskie, więc przerwa nigdy nie przecina linii
		const przedzialy = serie
			.map((se) => [Math.min(...se.p.map((d) => d.v)), Math.max(...se.p.map((d) => d.v))])
			.sort((a, b) => a[0] - b[0]);
		const grupy = [przedzialy[0]];
		for (const [a, b] of przedzialy.slice(1)) {
			const g = grupy[grupy.length - 1];
			if (a - g[1] > 3.5) grupy.push([a, b]);
			else g[1] = Math.max(g[1], b);
		}
		const pasy = grupy.map(([a, b]) => ({ od: Math.floor(a - 0.4), do: Math.ceil(b + 0.4) }));
		const px = (POLE - PRZERWA * (pasy.length - 1)) / pasy.reduce((s, p) => s + p.do - p.od, 0);
		let top = GORA;
		for (let j = pasy.length - 1; j >= 0; j--) {
			const p = pasy[j];
			p.top = top;
			p.dol = top + (p.do - p.od) * px;
			const krok = px >= 24 ? 1 : px >= 12 ? 2 : 5;
			p.linie = [];
			for (let z = Math.ceil(p.od / krok) * krok; z <= p.do; z += krok) p.linie.push(z);
			top = p.dol + PRZERWA;
		}
		const y = (w) => {
			const p = pasy.find((p) => w <= p.do) ?? pasy[pasy.length - 1];
			return p.dol - (w - p.od) * px;
		};
		return { pasy, wys: top - PRZERWA, y };
	}
	$: s = skala(serie);
	$: x = (i) => LEWO + 10 + (i * (szer - LEWO - prawo - 10)) / 10;
	$: wybrany = mies ?? 10;

	// podpisy przy wybranym miesiącu, rozsunięte tak, żeby się nie nakładały
	$: podpisy = serie
		.map((se) => ({ k: se.k, d: se.p.find((d) => d.i === wybrany) }))
		.filter((o) => o.d)
		.map((o) => ({ ...o, y: s.y(o.d.v) }))
		.sort((a, b) => a.y - b.y)
		.reduce((lista, o) => {
			const poprz = lista[lista.length - 1];
			lista.push({ ...o, ty: poprz ? Math.max(o.y, poprz.ty + 17) : o.y });
			return lista;
		}, []);

	function ruch(e) {
		const px = e.clientX - e.currentTarget.getBoundingClientRect().left;
		mies = Math.max(0, Math.min(10, Math.round(((px - LEWO - 10) / (szer - LEWO - prawo - 10)) * 10)));
	}
</script>

<div bind:clientWidth={szer}>
	<svg width="100%" height={s.wys + 30} role="img" aria-label="Cena wracającego miesiąc po miesiącu, cztery kanały"
		on:pointermove={ruch} on:pointerdown={ruch} on:pointerleave={() => (mies = null)}>
		{#each s.pasy as p, j}
			{#each p.linie as z}
				<line class="siatka" x1={LEWO} x2={szer - prawo} y1={s.y(z)} y2={s.y(z)} />
				<text class="os lewa" x={LEWO - 8} y={s.y(z) + 4}>{z} zł</text>
			{/each}
			{#if j > 0}
				<line class="przerwa" x1={LEWO} x2={szer - prawo} y1={p.dol + PRZERWA / 2} y2={p.dol + PRZERWA / 2} />
				<text class="os opis" x={(LEWO + szer - prawo) / 2} y={p.dol + PRZERWA / 2 + 4}>przerwa w skali</text>
			{/if}
		{/each}
		{#if mies != null}<line class="kursor" x1={x(mies)} x2={x(mies)} y1={GORA} y2={s.wys} />{/if}
		{#each serie as se}
			<polyline style="stroke:{kolory[se.k]}" points={se.p.map((d) => `${x(d.i)},${s.y(d.v)}`).join(' ')} />
			{#each se.p as d}
				<circle style="fill:{kolory[se.k]}" cx={x(d.i)} cy={s.y(d.v)} r={d.i === wybrany ? 6 : 4} />
			{/each}
		{/each}
		{#each podpisy as o}
			<text class="podpis" style="fill:{kolory[o.k]}" x={szer - prawo + 12} y={o.ty + 4}>{`${o.k.replace(' Ads', '')} ${zl(o.d.v)}`}</text>
		{/each}
		{#each MIES as m, i}<text class="os" class:ten={i === wybrany} x={x(i)} y={s.wys + 22}>{m}</text>{/each}
	</svg>
</div>

<style>
	svg{display:block;overflow:visible;touch-action:pan-y;margin-top:8px}
	polyline{fill:none;stroke-width:3;stroke-linejoin:round}
	.siatka{stroke:#e6e8f4}
	.przerwa{stroke:#9a9cb8;stroke-dasharray:4 5}
	.kursor{stroke:#000218;stroke-dasharray:2 3}
	text.os{text-anchor:middle;font-size:12px;fill:var(--mute)}
	text.os.lewa{text-anchor:end}
	text.os.opis{font-size:11px;paint-order:stroke;stroke:#fff;stroke-width:8px}
	text.os.ten{font-weight:800;fill:#000218}
	text.podpis{font-size:13px;font-weight:800}
</style>
