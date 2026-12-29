"use client";

import { Search } from "lucide-react";
import { usePreferences } from "@/lib/preferences";
import { marketplaceText } from "./i18n";

export function SearchBar() {
  const { language } = usePreferences();
  const label = marketplaceText[language].search.placeholder;
  return (
    <div className="search-field">
      <Search aria-hidden size={20} />
      <input type="search" aria-label={label} placeholder={label} disabled />
    </div>
  );
}
