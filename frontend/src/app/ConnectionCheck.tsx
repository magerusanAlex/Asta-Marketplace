"use client";

import { useEffect, useState } from "react";
import {
  Activity, ArrowRight, ArrowUpRight, CircleAlert, CircleCheck,
  Clock3, Database, Monitor, Server,
} from "lucide-react";
import { ApiError, apiFetch } from "@/lib/api";
import { locales, messages } from "@/lib/i18n";
import { usePreferences } from "@/lib/preferences";

type Check = {
  status: "checking" | "online" | "offline";
  detail?: "networkError" | "databaseError";
  at?: Date;
};

export function ConnectionCheck() {
  const { language } = usePreferences();
  const t = messages[language];
  const [check, setCheck] = useState<Check>({ status: "checking" });

  useEffect(() => {
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 8000);
    let active = true;

    async function verify() {
      try {
        const data = await apiFetch<{ status: string }>("/health", { signal: controller.signal });
        if (data.status !== "ok") throw new Error("Unexpected health response");
        if (active) setCheck({ status: "online", at: new Date() });
      } catch (error) {
        const databaseError = error instanceof ApiError &&
          error.status === 503 && error.code === "SERVICE_UNAVAILABLE";
        if (active) setCheck({
          status: "offline",
          detail: databaseError ? "databaseError" : "networkError",
          at: new Date(),
        });
      } finally {
        clearTimeout(timeout);
      }
    }

    void verify();
    return () => {
      active = false;
      clearTimeout(timeout);
      controller.abort();
    };
  }, []);

  const StatusIcon = check.status === "online" ? CircleCheck :
    check.status === "offline" ? CircleAlert : Clock3;

  return (
    <section className="panel flex flex-col" aria-labelledby="connection-title">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 id="connection-title" className="flex items-center gap-3">
          <Activity size={22} aria-hidden /> {t.connection}
        </h2>
        <span role="status" className={`status ${check.status}`}>
          <StatusIcon size={16} aria-hidden /> {t[check.status]}
        </span>
      </div>

      <div className="request-path">
        <span><Monitor aria-hidden />Next.js</span>
        <ArrowRight aria-hidden />
        <span><Server aria-hidden />FastAPI</span>
        <ArrowRight aria-hidden />
        <span><Database aria-hidden />PostgreSQL</span>
      </div>

      {check.detail && <p className="failure" role="alert">{t[check.detail]}</p>}
      <div className="panel-foot flex flex-wrap items-center justify-between gap-x-3">
        <a href="/api/health" target="_blank" rel="noreferrer">
          GET /api/health <ArrowUpRight aria-hidden size={16} />
        </a>
        <span>
          {check.at ? `${t.lastCheck} ${check.at.toLocaleTimeString(locales[language])}` : t.checkingDetail}
        </span>
      </div>
    </section>
  );
}
