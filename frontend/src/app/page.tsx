"use client";

import { RefreshCw, Tag } from "lucide-react";
import { useState } from "react";
import { ConnectionCheck } from "./ConnectionCheck";
import { messages } from "@/lib/i18n";
import { usePreferences } from "@/lib/preferences";
import { formatPrice } from "@/lib/price";

const exampleBani = 4990;

export default function Home() {
  const { language } = usePreferences();
  const t = messages[language];
  const [attempt, setAttempt] = useState(0);

  return (
    <div className="system-page">
      <div className="page-heading flex flex-wrap items-center justify-between gap-4">
        <h1>{t.title}</h1>
        <button type="button" className="refresh" onClick={() => setAttempt(attempt + 1)}>
          <RefreshCw aria-hidden size={17} /> {t.check}
        </button>
      </div>

      <div className="panels grid gap-6">
        <ConnectionCheck key={attempt} />
        <section className="panel flex flex-col" aria-labelledby="price-title">
          <h2 id="price-title" className="flex items-center gap-3">
            <Tag size={21} aria-hidden /> {t.price}
          </h2>
          <dl className="price-lines">
            <div>
              <dt>{t.amount}</dt>
              <dd className="tabular-nums">{exampleBani}</dd>
            </div>
            <div>
              <dt>{t.display}</dt>
              <dd className="price tabular-nums">{formatPrice(exampleBani, language)}</dd>
            </div>
          </dl>
          <p className="panel-foot">{t.note}</p>
        </section>
      </div>
    </div>
  );
}
