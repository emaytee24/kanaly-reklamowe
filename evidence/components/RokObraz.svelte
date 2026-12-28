<script>
	import { zl, num } from './fmt.js';
	export let data = [];
	const MIES = ['sty','lut','mar','kwi','maj','cze','lip','sie','wrz','paź','lis'];
	$: rows = Array.from(data ?? []);
	$: maxK = Math.max(...rows.map((r) => r.koszt), 1);
	$: maxC = Math.max(...rows.map((r) => r.cena), 1);
	$: panele = [
		{ tytul: 'Wydatki rosną', pole: 'koszt', max: maxK, klasa: 'koszt', opis: (v) => num(v / 1000) + ' tys. zł' },
		{ tytul: 'Cena wracającego prawie stoi', pole: 'cena', max: maxC, klasa: 'cena', opis: (v) => zl(v, 2) }
	];
</script>

<div class="obraz">
	{#each panele as p}
		<figure>
			<div class="tytul">{p.tytul}</div>
			<div class="slupki">
				{#each rows as r, i}
					<div class="m" title="{MIES[i]}: {p.opis(r[p.pole])}">
						<span class="v">{i === 0 || i === rows.length - 1 ? p.opis(r[p.pole]) : ''}</span>
						<i class={p.klasa} style="height:{(150 * r[p.pole]) / p.max}px"></i>
						<small>{MIES[i]}</small>
					</div>
				{/each}
			</div>
		</figure>
	{/each}
</div>

<style>
	.obraz{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:48px;margin:0 0 34px}
	figure{margin:0}
	.tytul{font-family:var(--display)!important;font-weight:900;font-size:34px;line-height:1.05;text-transform:uppercase;margin-bottom:10px}
	.slupki{display:flex;gap:6px;align-items:flex-end}
	.m{flex:1;display:flex;flex-direction:column;align-items:center;min-width:0}
	.m:first-child{align-items:flex-start}
	.m:last-child{align-items:flex-end}
	i{display:block;width:100%;border-radius:4px 4px 0 0}
	i.koszt{background:#2e325b}
	i.cena{background:#009a41}
	.v{font-size:13px;font-weight:800;white-space:nowrap;min-height:20px}
	small{font-size:11px;color:var(--mute);margin-top:4px}
</style>
