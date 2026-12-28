<script>
	import { zl, num } from './fmt.js';
	export let data = [];
	$: rows = Array.from(data ?? []);
	const osoby = Array.from({ length: 100 }, (_, i) => i);
</script>

<div class="obraz">
	{#each rows as r}
		<figure>
			<div class="kto">{r.kampania}</div>
			<div class="cena">Pobranie za <b>{zl(r.cena_pobrania, 2)}</b></div>
			<svg viewBox="0 0 280 92" role="img" aria-label="Wraca {num(r.wraca * 100)} osób na 100">
				{#each osoby as i}
					<g transform="translate({(i % 20) * 14 + 2},{Math.floor(i / 20) * 19})" class:wraca={i < Math.round(r.wraca * 100)}>
						<circle cx="5" cy="3.4" r="3.2" /><path d="M0 16v-4a5 5 0 0 1 10 0v4z" />
					</g>
				{/each}
			</svg>
			<div class="wynik"><b>{num(r.wraca * 100)}</b> ze 100 wraca</div>
			<div class="koszt">więc jeden wracający kosztuje <b>{zl(r.cena, 2)}</b></div>
		</figure>
	{/each}
</div>

<style>
	.obraz{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:48px;margin:0 0 34px}
	figure{margin:0}
	.kto{font-size:13px;font-weight:800;color:var(--mute);text-transform:uppercase;letter-spacing:.06em}
	.cena{font-size:20px;margin:2px 0 14px}
	svg{display:block;width:100%;height:auto}
	g{fill:#d3d6ea}
	g.wraca{fill:#009a41}
	.wynik{font-family:var(--display)!important;font-weight:900;font-size:40px;line-height:1;text-transform:uppercase;margin-top:12px}
	.wynik b{font-family:var(--display)!important;font-size:96px;line-height:.9}
	.koszt{font-size:15px;margin-top:4px}
</style>
