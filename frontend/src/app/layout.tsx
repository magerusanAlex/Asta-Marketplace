import type { Metadata } from "next";
import { cookies } from "next/headers";
import type { ReactNode } from "react";
import { Header } from "@/components/Header";
import { PreferencesProvider } from "@/lib/preferences";
import "./globals.css";

const appName = process.env.NEXT_PUBLIC_APP_NAME || "Marketplace";
export const metadata: Metadata = { title: appName };

export default async function RootLayout({ children }: { children: ReactNode }) {
  const saved = await cookies();
  const language = saved.get("language")?.value === "en" ? "en" : "ro";
  const theme = saved.get("theme")?.value === "dark" ? "dark" : "light";

  return (
    <html lang={language} data-theme={theme}>
      <body>
        <PreferencesProvider initial={{ language, theme }}>
          <Header name={appName} />
          <main className="container-width">{children}</main>
        </PreferencesProvider>
      </body>
    </html>
  );
}
