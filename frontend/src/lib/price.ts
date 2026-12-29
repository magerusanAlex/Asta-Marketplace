import { locales, type Language } from "./i18n.ts";

export function formatPrice(bani: number, language: Language): string {
  if (!Number.isSafeInteger(bani)) throw new TypeError("Expected integer bani");
  return new Intl.NumberFormat(locales[language], {
    style: "currency",
    currency: "RON",
    currencyDisplay: "code",
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(bani / 100);
}
