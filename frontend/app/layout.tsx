import './globals.css'
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'Driver Training School',
  description: 'Professional driver training with AI-powered support',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
