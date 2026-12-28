<script>
	import { num, zl, pct } from './fmt.js';
	export let label, value, format = 'num', digits = 0, note = '', hero = false;
	$: tekst = format === 'zl' ? zl(value, digits) : format === 'pct' ? pct(value, digits) : num(value, digits);
</script>

<div class="kpi" class:hero>
	<div class="l">{label}</div>
	<div class="v">{tekst}</div>
	<div class="n">{note}</div>
</div>

<style>
	.kpi{height:100%;box-sizing:border-box;margin:0;background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 20px;box-shadow:0 8px 24px -18px rgba(20,22,28,.25)}
	.kpi.hero{background:linear-gradient(135deg,#257de0,#5b4be0);border-color:transparent;color:#fff}
	.l{font-size:13px;color:var(--mute);font-weight:600}
	.v{font-size:30px;font-weight:750;letter-spacing:-.02em;margin:4px 0 2px;white-space:nowrap}
	.n{font-size:12px;color:var(--mute)}
	.hero .l,.hero .n{color:rgba(255,255,255,.8)}
</style>
