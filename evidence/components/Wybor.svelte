<script>
	// Własna lista wyboru: kolejność pozycji jest stała (lista z biblioteki przenosiła zaznaczoną na górę)
	import { getInputContext } from '@evidence-dev/sdk/utils/svelte';
	export let name, title, defaultValue = '%';
	export let data = null, value = null, label = null; // opcje z zapytania
	export let opcje = []; // albo stałe pary [wartość, etykieta]
	export let wszystkie = false; // dodaje pozycję „wszystkie” na początku
	const inputs = getInputContext();

	let wybrane = defaultValue;
	$: lista = [
		...(wszystkie ? [['%', 'wszystkie']] : []),
		...opcje,
		...Array.from(data ?? []).map((r) => [r[value], r[label ?? value]])
	];
	// np. po zmianie kanału wybrana kampania może zniknąć z listy
	$: if (data?.length && !lista.some(([v]) => v === wybrane)) wybrane = defaultValue;
	$: $inputs[name] = { value: wybrane, label: lista.find(([v]) => v === wybrane)?.[1] ?? '' };
</script>

<label>
	<span>{title}</span>
	<select bind:value={wybrane}>
		{#each lista as [v, l] (v)}<option value={v}>{l}</option>{/each}
	</select>
</label>

<style>
	label{display:inline-flex;align-items:center;gap:8px;margin:0 8px 8px 0;padding:0 8px 0 12px;height:32px;border:1px solid #d3d6ea;border-radius:8px;font-size:13px}
	span{color:var(--mute);border-right:1px solid #d3d6ea;padding-right:8px}
	select{background:transparent;border:0;font-weight:600;cursor:pointer;max-width:220px;color:var(--ink)}
	@media print{label{display:none}}
</style>
