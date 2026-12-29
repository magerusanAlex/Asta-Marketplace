import Link from "next/link";
import { Store } from "lucide-react";
import { AccountMenu } from "@/features/identity/AccountMenu";
import { SearchBar } from "@/features/marketplace/SearchBar";
import { CartLink } from "@/features/shopping/CartLink";
import { PreferenceControls } from "@/components/ui/PreferenceControls";

export function Header({ name }: { name: string }) {
  return (
    <header className="site-header">
      <div className="container-width header-grid">
        <Link href="/" className="brand">
          <Store aria-hidden size={29} strokeWidth={2.2} />
          <span className="truncate">{name}</span>
        </Link>
        <SearchBar />
        <PreferenceControls />
        <div className="account-actions flex items-center">
          <AccountMenu />
          <CartLink />
        </div>
      </div>
    </header>
  );
}
