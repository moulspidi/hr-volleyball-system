import "./globals.css";
import type { Metadata, Viewport } from "next";
import ServiceWorker from "@/components/service-worker";

export const metadata: Metadata = {
  title: "VolleyOS",
  description: "Gestión y planificación de voleibol",
  manifest: "/manifest.webmanifest",
};
export const viewport: Viewport = { themeColor: "#6d5dfc", width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="es"><body><ServiceWorker />{children}</body></html>;
}
