import type { Metadata } from "next";
import { Inter } from "next/font/google"; // Use Google Font instead of local file
import "./globals.css";

// Initialize the font
const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "News Summarizer",
  description: "Real-time news summarizer built with Next.js and Python",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={inter.className}>
        {children}
      </body>
    </html>
  );
}