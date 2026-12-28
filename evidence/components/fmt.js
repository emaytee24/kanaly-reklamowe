export const num = (v, d = 0) =>
	v === null || v === undefined || Number.isNaN(Number(v))
		? '–'
		: Number(v).toLocaleString('pl-PL', { minimumFractionDigits: d, maximumFractionDigits: d, useGrouping: 'always' });
export const zl = (v, d = 0) => (v === null || v === undefined ? '–' : num(v, d) + ' zł');
export const pct = (v, d = 1) => (v === null || v === undefined ? '–' : num(v * 100, d) + '%');
export const kolory = { 'Meta Ads': '#257de0', 'Google Ads': '#00b894', 'Apple Ads': '#f2a600', 'TikTok Ads': '#f47230' };
