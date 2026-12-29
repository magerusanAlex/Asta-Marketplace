"use client";

import { createContext, useContext, useState, type ReactNode } from "react";
import type { Language, Theme } from "./i18n";

type Preferences = {
  language: Language;
  theme: Theme;
};

type Controls = Preferences & {
  setLanguage: (value: Language) => void;
  setTheme: (value: Theme) => void;
};

const PreferencesContext = createContext<Controls | null>(null);

function savePreference(name: keyof Preferences, value: string) {
  document.cookie = `${name}=${value}; Path=/; Max-Age=31536000; SameSite=Lax`;
}

export function PreferencesProvider({ initial, children }: {
  initial: Preferences;
  children: ReactNode;
}) {
  const [language, updateLanguage] = useState(initial.language);
  const [theme, updateTheme] = useState(initial.theme);

  function setLanguage(value: Language) {
    savePreference("language", value);
    document.documentElement.lang = value;
    updateLanguage(value);
  }

  function setTheme(value: Theme) {
    savePreference("theme", value);
    document.documentElement.dataset.theme = value;
    updateTheme(value);
  }

  return (
    <PreferencesContext.Provider value={{ language, theme, setLanguage, setTheme }}>
      {children}
    </PreferencesContext.Provider>
  );
}

export function usePreferences() {
  const preferences = useContext(PreferencesContext);
  if (!preferences) throw new Error("Missing PreferencesProvider");
  return preferences;
}
