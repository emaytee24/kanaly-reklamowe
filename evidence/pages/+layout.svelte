<script>
	import '@evidence-dev/tailwind/fonts.css';
	import '../app.css';
	import { EvidenceDefaultLayout } from '@evidence-dev/core-components';
	import { afterNavigate } from '$app/navigation';
	import { tick } from 'svelte';
	export let data;

	// zaznacza w menu stronę, na której jesteśmy
	const bezUkosnika = (p) => p.replace(/\/+$/, '');
	afterNavigate(async () => {
		await tick();
		for (const a of document.querySelectorAll('aside a[href]'))
			a.classList.toggle('tu', bezUkosnika(a.pathname) === bezUkosnika(location.pathname));
	});
</script>

<EvidenceDefaultLayout {data} title="Kanały reklamowe" maxWidth={1400} homePageName="Czy budżet pracuje?" hideTOC={true} hideBreadcrumbs={true} builtWithEvidence={false} neverShowQueries={false}>
	<slot slot="content" />
</EvidenceDefaultLayout>
