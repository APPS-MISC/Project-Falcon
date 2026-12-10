import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import "./globals.css";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: "CODE NAME: PROJECT FALCON — Programme Command Centre",
  description:
    "Stakeholder command centre for the controlled programme establishing a scalable, AI-ready engineering enterprise.",
  icons: {
    icon: "/Project-Falcon/favicon.svg",
    shortcut: "/Project-Falcon/favicon.svg",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <head>
        <script dangerouslySetInnerHTML={{ __html: "(function () {\n  var url = new URL(window.location.href);\n  var changed = false;\n  Array.from(url.searchParams.keys()).forEach(function (key) {\n    if (/^utm_/i.test(key)) {\n      url.searchParams.delete(key);\n      changed = true;\n    }\n  });\n  if (changed) {\n    window.history.replaceState(window.history.state, \"\", url.pathname + url.search + url.hash);\n  }\n})();" }} />
      </head>
      <body
        className={`${geistSans.variable} ${geistMono.variable} antialiased`}
      >
        {children}
      </body>
    </html>
  );
}
