import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "ScentFeel — Discover Perfume by Feeling | Kindly Creative",
  description:
    "Find your perfect fragrance through emotions and vibes, not brand names or notes. A Kindly Creative project.",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link
          rel="preconnect"
          href="https://fonts.gstatic.com"
          crossOrigin="anonymous"
        />
        <link
          href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400..900;1,400..900&family=Inter:wght@300;400;500;600;700&display=swap"
          rel="stylesheet"
        />
      </head>
      <body className="bg-bg text-text film-grain">{children}</body>
    </html>
  );
}
