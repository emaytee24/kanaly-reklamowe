<script>
	import '@evidence-dev/tailwind/fonts.css';
	import '../app.css';
	import { EvidenceDefaultLayout } from '@evidence-dev/core-components';
	import { afterNavigate } from '$app/navigation';
	export let data;

	// zaznacza w menu stronę, na której jesteśmy (styl w app.css)
	afterNavigate(() => {
		const czesci = location.pathname.split('/').filter(Boolean);
		document.documentElement.dataset.strona =
			['gdzie-dolozyc', 'trend', 'czy-ufac'].find((s) => czesci.includes(s)) ?? 'start';
	});
</script>

<EvidenceDefaultLayout {data} title="Kanały reklamowe" maxWidth={1400} homePageName="Czy budżet pracuje?" hideTOC={true} hideBreadcrumbs={true} builtWithEvidence={false} neverShowQueries={false}>
	<slot slot="content" />
</EvidenceDefaultLayout>
