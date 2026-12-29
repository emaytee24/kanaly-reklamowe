<script>
	export let data = [];
	const nazwy = {
		GOOG_AND_UAC_Installs: 'Google, Android (instalacje)',
		GOOG_AND_UAC_tCPA: 'Google, Android (koszt docelowy)',
		META_IOS_Advantage: 'Meta, iPhone „Advantage”',
		META_IOS_Broad: 'Meta, iPhone „szeroka”'
	};
	const nasz = { GOOG_AND_UAC_Installs: 1, GOOG_AND_UAC_tCPA: 1, META_IOS_Advantage: 2 };
	const f = (v) => Math.round(v).toLocaleString('pl-PL', { useGrouping: 'always' });
	const p = (v) => v.toLocaleString('pl-PL', { maximumFractionDigits: 1 });

	let cw = { ...nasz };

	$: wiersze = Array.from(data);
	$: cele = Object.keys(nazwy).map((k) => wiersze.find((r) => r.kampania === k)).filter(Boolean);
	$: zrodla = wiersze.filter((r) => r.rola === 'zrodlo');
	$: pula = zrodla.reduce((s, r) => s + r.koszt, 0);
	$: tracimy = zrodla.reduce((s, r) => s + r.wracajacy, 0);
	$: zostalo = 4 - Object.values(cw).reduce((s, v) => s + v, 0);

	const zysk = (r, n, pula) => r.wracajacy * ((1 + (pula * n) / 4 / r.koszt) ** r.elastycznosc - 1);
	const netto = (uklad, cele, pula, tracimy) => cele.reduce((s, r) => s + zysk(r, uklad[r.kampania] ?? 0, pula), 0) - tracimy;

	$: wynik = netto(cw, cele, pula, tracimy);
	$: wynikPlanu = netto(nasz, cele, pula, tracimy);
	$: procent = wiersze.length ? (100 * wynik) / wiersze[0].wracajacy_wszyscy : 0;
	$: iphone = (cw.META_IOS_Advantage ?? 0) + (cw.META_IOS_Broad ?? 0);
	$: duzo = cele.filter((r) => (pula * (cw[r.kampania] ?? 0)) / 4 / r.koszt > 1);

	// „skąd ta liczba”: zysk w lepszych reklamach minus strata po słabych
	$: stracimy = Math.round(tracimy);
	$: zyskamy = Math.round(wynik) + stracimy;
	// ile razy więcej pobrań daje dwa razy większy wydatek (2 do potęgi e)
	$: razy = cele.map((r) => 2 ** r.elastycznosc);
	$: razyOd = razy.length ? Math.min(...razy) : 0;
	$: razyDo = razy.length ? Math.max(...razy) : 0;

	const zmien = (k, o) => (cw = { ...cw, [k]: (cw[k] ?? 0) + o });
</script>

{#if cele.length}
<div class="card">
	<h3>Gdzie przenieść {f(pula / 1000)} tys. zł?</h3>
	<p class="sub">To 4 części po {p(Math.round(pula / 400) / 10)} tys. zł. Minusem zabierz część, plusem daj ją gdzie indziej. Wynik liczy się od razu.</p>

	<div class="uklad">
		<div>
			{#each cele as r}
				<div class="wiersz">
					<div class="nazwa">
						<b>{nazwy[r.kampania]}</b>
						<span>wracający dziś po {(r.koszt / r.wracajacy).toLocaleString('pl-PL', { minimumFractionDigits: 2, maximumFractionDigits: 2 })} zł</span>
					</div>
					<button aria-label="zabierz część: {nazwy[r.kampania]}" disabled={!cw[r.kampania]} on:click={() => zmien(r.kampania, -1)}>−</button>
					<div class="kostki" aria-label="{cw[r.kampania] ?? 0} z 4 części">
						{#each [0, 1, 2, 3] as i}<i class:pelna={i < (cw[r.kampania] ?? 0)}></i>{/each}
					</div>
					<button aria-label="dodaj część: {nazwy[r.kampania]}" disabled={zostalo === 0} on:click={() => zmien(r.kampania, 1)}>+</button>
				</div>
			{/each}
			<div class="akcje">
				<button on:click={() => (cw = { ...nasz })}>Nasza propozycja</button>
				<button on:click={() => (cw = {})}>Wyczyść</button>
			</div>
		</div>

		<div class="wynik" aria-live="polite">
			{#if zostalo > 0}
				<span>Do rozdania</span>
				<strong>{zostalo}</strong>
				<span>{zostalo === 1 ? 'część' : 'części'}. Kliknij plus.</span>
			{:else}
				<span>Więcej wracających z reklam</span>
				<strong>{procent >= 0 ? '+' : ''}{p(procent)}%</strong>
				<span>{wynik >= 0 ? '+' : ''}{f(wynik)} osób w skali roku</span>
				<small>
					{#if Math.round(wynik) === Math.round(wynikPlanu)}To tyle co nasza propozycja.
					{:else}{f(Math.abs(wynik - wynikPlanu))} osób {wynik > wynikPlanu ? 'więcej' : 'mniej'} niż nasza propozycja.{/if}
				</small>
			{/if}
		</div>
	</div>

	{#if zostalo === 0 && iphone > 2}
		<p class="uwaga">Uwaga: ponad połowa idzie z Androida na iPhony. Nie wiemy, ilu nowych właścicieli iPhonów da się jeszcze dotrzeć.</p>
	{/if}
	{#if duzo.length}
		<p class="uwaga">Uwaga: budżet tej kampanii rośnie ponad dwukrotnie. Tak dużej zmiany nie mamy w danych, więc wynik jest mniej pewny.</p>
	{/if}
</div>

<div class="card skad">
	<h3>Skąd ta liczba?</h3>

	<div class="rownanie">
		<div class="skladnik zysk"><strong>{zostalo ? '?' : '+' + f(zyskamy)}</strong><span>osób dadzą reklamy, którym dokładamy</span></div>
		<b aria-label="minus">−</b>
		<div class="skladnik strata"><strong>{f(stracimy)}</strong><span>osób tracimy, wyłączając dwie słabe</span></div>
		<b aria-label="równa się">=</b>
		<div class="skladnik"><strong>{zostalo ? '?' : (wynik >= 0 ? '+' : '') + f(wynik)}</strong><span>więcej wracających w roku</span></div>
	</div>

	<div class="drozenie">
		<p><b>Dokładamy ostrożnie:</b> dwa razy więcej pieniędzy to nie dwa razy więcej ludzi.</p>
		<div class="belka"><span>wydatki</span><div><i style="width:100%"></i></div><em>2 razy więcej</em></div>
		<div class="belka"><span>pobrania</span><div><i class="ziel" style="width:{((razyOd + razyDo) / 4) * 100}%"></i></div><em>{p(Math.round(razyOd * 10) / 10)}–{p(Math.round(razyDo * 10) / 10)} razy więcej</em></div>
	</div>

	<p class="zrodlo">Na podstawie 151 716 pobrań z reklam, styczeń–listopad 2026. To szacunek, nie obietnica: tak dużych zmian budżetu jeszcze nie testowaliśmy.</p>
</div>
{/if}

<style>
	.uklad{display:grid;grid-template-columns:1fr 280px;gap:24px;margin:14px 0}
	.wiersz{display:grid;grid-template-columns:1fr 36px 132px 36px;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid #e6e8f4}
	.nazwa{display:flex;flex-direction:column}
	.nazwa span{font-size:12px;color:var(--mute)}
	button{height:36px;border:1px solid #d3d6ea;border-radius:8px;background:#fff;color:var(--ink);font-weight:700;font-size:18px;cursor:pointer}
	button:disabled{opacity:.3;cursor:default}
	.kostki{display:grid;grid-template-columns:repeat(4,1fr);gap:4px}
	.kostki i{height:28px;border-radius:5px;background:#e6e8f4}
	.kostki i.pelna{background:#009a41}
	.akcje{display:flex;gap:8px;margin-top:14px}
	.akcje button{font-size:13px;padding:0 14px}
	.wynik{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:6px;padding:20px;border-radius:14px;background:#000218;color:#fff}
	.wynik strong{font-family:'Sofia Sans Extra Condensed',sans-serif;font-size:72px;line-height:1}
	.wynik small{opacity:.75;margin-top:8px}
	.rownanie{display:grid;grid-template-columns:1fr auto 1fr auto 1fr;gap:18px;align-items:start;margin:18px 0 8px;padding-bottom:26px;border-bottom:3px solid var(--ink)}
	.rownanie>b{font-size:44px;line-height:64px}
	.skladnik{display:flex;flex-direction:column;gap:6px}
	.skladnik strong{font-family:'Sofia Sans Extra Condensed',sans-serif;font-size:72px;line-height:64px;white-space:nowrap}
	.skladnik span{font-size:14px;max-width:200px}
	.zysk strong{color:#009a41}.strata strong{color:#f5003f}
	.drozenie p{font-size:17px;margin:22px 0 14px}
	.belka{display:grid;grid-template-columns:80px 1fr 130px;gap:12px;align-items:center;margin:8px 0}
	.belka span{font-size:13px;color:var(--mute)}
	.belka i{display:block;height:26px;background:var(--ink)}
	.belka i.ziel{background:#009a41}
	.belka em{font-style:normal;font-weight:800;font-size:14px}
	.zrodlo{margin:22px 0 0;font-size:13px;color:var(--mute)}
	.uwaga{margin:8px 0;padding:10px 14px;border-radius:10px;background:#fff0f3;color:#8a0024;font-size:14px}
	@media (max-width:800px){.rownanie{grid-template-columns:1fr;gap:6px}.rownanie>b{line-height:32px;font-size:32px}.belka{grid-template-columns:64px 1fr;}.belka em{grid-column:2}.uklad{grid-template-columns:1fr}.wiersz{grid-template-columns:36px 1fr 36px}.nazwa{grid-column:1/-1}}
</style>
