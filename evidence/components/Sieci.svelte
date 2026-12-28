<script>
	import { num } from './fmt.js';
	export let data = [];
	$: rows = Array.from(data ?? []);
	$: ile = Math.ceil(Math.max(...rows.map((r) => r.krotnosc), 1) * 10);
	// ile z i-tego ludzika się należy (ostatni bywa niepełny)
	const czesc = (r, i) => Math.max(0, Math.min(1, r.krotnosc * 10 - i));
</script>

{#each rows as r}
	<div class="row">
		<div class="name">{r.kanal}<small>{r.opis}</small></div>
		<svg viewBox="0 0 {ile * 13} 16" preserveAspectRatio="xMinYMid meet" role="img" aria-label="Na 10 osób u nas {r.kanal} zgłasza {num(r.krotnosc * 10)}">
			{#each Array(ile) as _, i}
				{#if czesc(r, i) > 0}
					<svg x={i * 13} width={10 * czesc(r, i)} height="16" viewBox="0 0 {10 * czesc(r, i)} 16" class:nasze={i < 10}>
						<circle cx="5" cy="3.4" r="3.2" /><path d="M0 16v-4a5 5 0 0 1 10 0v4z" />
					</svg>
				{/if}
			{/each}
		</svg>
		<b>{num(r.krotnosc * 10)}</b>
	</div>
{/each}

<style>
	.row{display:grid;grid-template-columns:minmax(120px,200px) 1fr 70px;gap:14px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line)}
	.row:last-child{border:0}
	.name{font-size:15px;font-weight:700}
	small{display:block;font-weight:400;font-size:12px;color:var(--mute)}
	svg{display:block;width:100%;height:auto;fill:#f5003f}
	svg svg{width:auto}
	svg.nasze{fill:#2e325b}
	b{font-family:var(--display)!important;font-weight:900;font-size:40px;line-height:1;text-align:right}
	@media(max-width:640px){.row{grid-template-columns:1fr 64px;row-gap:6px}.name{grid-column:1;grid-row:1}b{grid-column:2;grid-row:1}.row>svg{grid-column:1/-1;grid-row:2}}
</style>
