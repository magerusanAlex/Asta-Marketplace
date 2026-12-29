"use client";

import { ShoppingCart } from "lucide-react";
import { usePreferences } from "@/lib/preferences";
import { shoppingText } from "./i18n";

export function CartLink() {
  const { language } = usePreferences();
  const label = shoppingText[language].cart;
  return (
    <button className="header-slot" type="button" disabled aria-label={label}>
      <ShoppingCart aria-hidden size={21} />
      <span className="hidden lg:inline">{label}</span>
    </button>
  );
}
