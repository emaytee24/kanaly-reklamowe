<script>
	import '@evidence-dev/tailwind/fonts.css';
	import '../app.css';
	import { EvidenceDefaultLayout } from '@evidence-dev/core-components';
	export let data;
</script>

<EvidenceDefaultLayout {data} title="Kanały reklamowe" maxWidth={1400} homePageName="Czy budżet pracuje?" hideTOC={true} hideBreadcrumbs={true} builtWithEvidence={false} neverShowQueries={false}>
	<slot slot="content" />
</EvidenceDefaultLayout>
