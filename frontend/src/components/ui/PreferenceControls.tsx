"use client";

import { Moon, Sun } from "lucide-react";
import { messages } from "@/lib/i18n";
import { usePreferences } from "@/lib/preferences";

export function PreferenceControls() {
  const { language, theme, setLanguage, setTheme } = usePreferences();
  const t = messages[language];
  const nextTheme = theme === "light" ? "dark" : "light";

  return (
    <div className="preferences flex items-center gap-2">
      <div role="group" aria-label={t.language} className="language-switch flex">
        {(["ro", "en"] as const).map((value) => (
          <button type="button" key={value} lang={value}
            aria-pressed={language === value} onClick={() => setLanguage(value)}>
            {value.toUpperCase()}
          </button>
        ))}
      </div>
      <button type="button" className="theme-toggle" aria-label={t[nextTheme]}
        title={t[nextTheme]} onClick={() => setTheme(nextTheme)}>
        {theme === "light" ? <Moon aria-hidden size={21} /> : <Sun aria-hidden size={22} />}
      </button>
    </div>
  );
}
