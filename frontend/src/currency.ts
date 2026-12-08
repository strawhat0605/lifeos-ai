export type CurrencyOption = {code:string; name:string};
const fallback = ['USD','EUR','GBP','INR','JPY','CNY','CAD','AUD','CHF','SGD','AED','NZD','ZAR','BRL','MXN','KRW','SEK','NOK','DKK','PLN','THB','IDR','MYR','PHP','SAR','TRY','EGP','NGN','KES','BDT','PKR','LKR','VND','HKD','TWD','ILS','QAR','KWD','BHD','OMR','CLP','COP','ARS','PEN','UAH','CZK','HUF','RON','ISK','GHS','MAD'];
export function getCurrencyCodes(): string[] {
  const supported = (Intl as unknown as {supportedValuesOf?: (key:string)=>string[]}).supportedValuesOf;
  const codes = supported ? supported('currency') : fallback;
  return [...new Set([...codes, ...fallback])].sort();
}
export function currencyName(code:string, locale='en'):string {
  try { return new Intl.DisplayNames([locale], {type:'currency'}).of(code) ?? code; } catch { return code; }
}
export function formatMoney(amount:number, currency:string, locale='en-IN'):string {
  if (!Number.isFinite(amount)) throw new RangeError('Amount must be a finite number');
  try { return new Intl.NumberFormat(locale, {style:'currency', currency, maximumFractionDigits:2}).format(amount); }
  catch { return `${currency} ${new Intl.NumberFormat(locale,{maximumFractionDigits:2}).format(amount)}`; }
}
export type FxQuote = { base:string; date:string; rates:Record<string,number> };
let cachedQuote:FxQuote|undefined; let cachedAt=0;
export async function fetchFxQuote(base='INR'):Promise<FxQuote>{
  if(cachedQuote?.base===base && Date.now()-cachedAt<3600000) return cachedQuote;
  const response=await fetch(`https://open.er-api.com/v6/latest/${encodeURIComponent(base)}`);
  if(!response.ok) throw new Error('FX service unavailable');
  const data=await response.json() as {result:string;time_last_update_utc:string;rates:Record<string,number>};
  if(data.result!=='success'||!data.rates) throw new Error('Invalid FX response');
  cachedQuote={base,date:data.time_last_update_utc,rates:data.rates};cachedAt=Date.now();return cachedQuote;
}
export function convertAmount(amount:number,quote:FxQuote,target:string):number{
  if(!Number.isFinite(amount)) throw new RangeError('Amount must be finite');
  const rate=quote.rates[target];if(!Number.isFinite(rate)||rate<=0)throw new Error(`Missing FX rate for ${target}`);
  return amount*rate;
}
