<script>
	import { zl, num } from './fmt.js';
	export let data = [];
	$: rows = Array.from(data ?? []);
</script>

<div class="obraz">
	<div class="tytul">Co kupuje 1000 zł? Tyle wracających osób</div>
	{#each rows as r}
		<div class="row" class:zle={r.ruch === 'Zabrać'}>
			<div class="kto"><em>{r.ruch}</em>{r.kampania}<small>wracający po {zl(r.cena, 2)}</small></div>
			<svg viewBox="0 0 {48 * 9} {Math.ceil(150 / 48) * 14}" preserveAspectRatio="xMinYMid meet" role="img" aria-label="{num(1000 / r.cena)} wracających za 1000 zł">
				{#each Array(Math.round(1000 / r.cena)) as _, i}
					<g transform="translate({(i % 48) * 9},{Math.floor(i / 48) * 14})"><circle cx="3.5" cy="2.6" r="2.4" /><path d="M0 12v-3a3.5 3.5 0 0 1 7 0v3z" /></g>
				{/each}
			</svg>
			<b>{num(1000 / r.cena)}</b>
		</div>
	{/each}
	<p>To średnie ceny z całego roku. Gdy dołożymy pieniędzy do dobrej reklamy, każda następna osoba będzie zwykle kosztować więcej. Dlatego nie obiecujemy kilka razy więcej, tylko 7–13% więcej wracających ze wszystkich reklam.</p>
</div>

<style>
	.obraz{margin:0 0 34px}
	.tytul{font-family:var(--display)!important;font-weight:900;font-size:34px;line-height:1.05;text-transform:uppercase;margin-bottom:6px}
	.row{display:grid;grid-template-columns:minmax(150px,250px) 1fr 80px;gap:16px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line)}
	.kto{font-size:14px;font-weight:700;line-height:1.35}
	em{display:block;font-style:normal;font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:.08em;color:#00702d}
	.zle em{color:#c00032}
	small{display:block;font-weight:400;font-size:12px;color:var(--mute)}
	svg{display:block;width:100%;height:auto;fill:#009a41}
	.zle svg{fill:#f5003f}
	b{font-family:var(--display)!important;font-weight:900;font-size:52px;line-height:1;text-align:right}
	p{font-size:13px;color:var(--mute);margin:10px 0 0}
	@media(max-width:640px){.row{grid-template-columns:1fr 64px}.kto{grid-column:1/-1}b{font-size:40px}}
</style>
