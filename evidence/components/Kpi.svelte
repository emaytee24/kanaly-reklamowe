<script>
	import { num, zl, pct } from './fmt.js';
	export let label, value, format = 'num', digits = 0, note = '', hero = false;
	$: tekst = format === 'zl' ? zl(value, digits) : format === 'pct' ? pct(value, digits) : num(value, digits);
</script>

<div class="kpi" class:hero>
	<div class="l">{label}</div>
	<div class="v">{tekst}</div>
	{#if note}<div class="n">{note}</div>{/if}
</div>

<style>
	.kpi{height:100%;box-sizing:border-box;background:var(--card);border-radius:22px;padding:20px 22px;display:flex;flex-direction:column;justify-content:flex-start;min-height:148px}
	.kpi.hero{background:var(--navy);color:#fff}
	.l{font-size:13px;color:var(--mute);font-weight:700}
	.v{font-family:var(--display)!important;font-weight:900;font-size:clamp(28px,2.4vw,35px);line-height:1;white-space:nowrap;margin:6px 0 10px;font-variant-numeric:tabular-nums}
	.hero .v{font-size:clamp(64px,7vw,92px);line-height:.9}
	.n{align-self:flex-start;font-size:11px;font-weight:700;color:var(--mute);background:var(--bg);border-radius:99px;padding:3px 10px;line-height:1.5}
	.hero .l{color:#b9bdd6}
	.hero .n{background:rgba(255,255,255,.12);color:#fff}
</style>
