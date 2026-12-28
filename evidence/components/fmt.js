export const num = (v, d = 0) =>
	v === null || v === undefined || Number.isNaN(Number(v))
		? '–'
		: Number(v).toLocaleString('pl-PL', { minimumFractionDigits: d, maximumFractionDigits: d, useGrouping: 'always' });
export const zl = (v, d = 0) => (v === null || v === undefined ? '–' : num(v, d) + ' zł');
export const pct = (v, d = 1) => (v === null || v === undefined ? '–' : num(v * 100, d) + '%');
export const kolory = { 'Meta Ads': '#4a55d6', 'Google Ads': '#1fa8a8', 'Apple Ads': '#a45ad6', 'TikTok Ads': '#e08a00' };
