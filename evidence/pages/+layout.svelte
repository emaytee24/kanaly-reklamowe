<script>
	import '@evidence-dev/tailwind/fonts.css';
	import '@fontsource/manrope/400.css';
	import '@fontsource/manrope/500.css';
	import '@fontsource/manrope/700.css';
	import '@fontsource/manrope/800.css';
	import '@fontsource/sofia-sans/800.css';
	import '@fontsource/sofia-sans/900.css';
	import '@fontsource/sofia-sans-extra-condensed/900.css';
	import '../app.css';
	import { EvidenceDefaultLayout } from '@evidence-dev/core-components';
	import { afterNavigate } from '$app/navigation';
	export let data;

	const baza = '/kanaly-reklamowe'; // to samo co deployment.basePath w evidence.config.yaml
	const strony = [
		['', 'Czy budżet pracuje?'],
		['gdzie-dolozyc', 'Gdzie dołożyć?'],
		['trend', 'Jak było w roku?'],
		['czy-ufac', 'Czy ufać liczbom?']
	];
	let tu = '';
	afterNavigate(() => {
		const czesci = location.pathname.split('/').filter(Boolean);
		tu = strony.map((s) => s[0]).find((s) => s && czesci.includes(s)) ?? '';
	});
</script>

<aside class="side">
	<div class="brand"><div class="dots"><i /><i /><i /></div>Kanały<br />reklamowe</div>
	<nav>
		{#each strony as [adres, nazwa]}
			<a class:on={tu === adres} href="{baza}/{adres}">{nazwa}</a>
		{/each}
	</nav>
	<div class="foot"><b>Styczeń–listopad 2026</b>Wracający: szuka lub czyta między 2. a 7. dniem od instalacji.</div>
</aside>

<div class="shell">
	<EvidenceDefaultLayout {data} hideSidebar={true} hideHeader={true} hideBreadcrumbs={true} hideTOC={true} builtWithEvidence={false} maxWidth={1180}>
		<slot slot="content" />
	</EvidenceDefaultLayout>
</div>
