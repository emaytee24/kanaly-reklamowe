<script>
	import { num, zl, pct } from './fmt.js';
	export let label, value, format = 'num', digits = 0, note = '', hero = false;
	$: tekst = format === 'zl' ? zl(value, digits) : format === 'pct' ? pct(value, digits) : num(value, digits);
</script>

<div class="kpi" class:hero>
	{#if hero}<div class="dots"><i /><i /><i /></div>{/if}
	<div class="l">{label}</div>
	<div class="v">{tekst}</div>
	{#if note}<div class="n">{note}</div>{/if}
</div>

<style>
	.kpi{height:100%;box-sizing:border-box;background:var(--card);border-radius:22px;padding:20px 22px;box-shadow:0 20px 40px -32px rgba(46,50,91,.45);display:flex;flex-direction:column;justify-content:flex-start;min-height:148px}
	.kpi.hero{background:var(--navy);color:#fff;box-shadow:0 22px 34px -22px rgba(0,2,24,.75)}
	.l{font-size:13px;color:var(--mute);font-weight:700}
	.v{font-family:var(--display)!important;font-weight:900;font-size:clamp(28px,2.4vw,35px);line-height:1;white-space:nowrap;margin:6px 0 10px;font-variant-numeric:tabular-nums}
	.hero .v{font-size:clamp(64px,7vw,92px);line-height:.9}
	.n{align-self:flex-start;font-size:11px;font-weight:700;color:var(--mute);background:var(--bg);border-radius:99px;padding:3px 10px;line-height:1.5}
	.hero .l{color:#b9bdd6}
	.hero .n{background:rgba(255,255,255,.12);color:#fff}
	.hero .dots{margin-bottom:auto}
</style>
