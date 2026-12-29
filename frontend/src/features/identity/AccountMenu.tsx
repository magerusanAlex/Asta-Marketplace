"use client";

import { UserRound } from "lucide-react";
import { usePreferences } from "@/lib/preferences";
import { identityText } from "./i18n";

export function AccountMenu() {
  const { language } = usePreferences();
  const label = identityText[language].account;
  return (
    <button className="header-slot" type="button" disabled aria-label={label}>
      <UserRound aria-hidden size={21} />
      <span className="hidden lg:inline">{label}</span>
    </button>
  );
}
