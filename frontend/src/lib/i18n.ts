export type Language = "ro" | "en";
export type Theme = "light" | "dark";

export const locales = { ro: "ro-RO", en: "en-GB" };

const ro = {
  language: "Limba",
  light: "Activeaza tema deschisa",
  dark: "Activeaza tema intunecata",
  title: "Verificare sistem",
  check: "Verifica din nou",
  connection: "Conexiune API",
  checking: "Se verifica",
  online: "Disponibil",
  offline: "Indisponibil",
  lastCheck: "Ultima verificare",
  checkingDetail: "Asteptam raspunsul serverului.",
  databaseError: "API-ul a raspuns, dar verificarea bazei de date a esuat.",
  networkError: "Nu am putut confirma conexiunea. Verifica serviciile si incearca din nou.",
  price: "Afisarea pretului",
  amount: "Suma in bani",
  display: "Pret afisat",
  note: "Schimba limba pentru a verifica formatul pretului.",
};

const en: typeof ro = {
  language: "Language",
  light: "Switch to light mode",
  dark: "Switch to dark mode",
  title: "System check",
  check: "Check again",
  connection: "API connection",
  checking: "Checking",
  online: "Available",
  offline: "Unavailable",
  lastCheck: "Last checked",
  checkingDetail: "Waiting for a server response.",
  databaseError: "The API responded, but the database check failed.",
  networkError: "Could not verify the connection. Check the services and try again.",
  price: "Price formatting",
  amount: "Amount in bani",
  display: "Display price",
  note: "Switch languages to check the price format.",
};

export const messages = { ro, en };
