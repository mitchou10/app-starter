import type { ReactNode } from 'react'
import { Container } from '@/components/Container'

export function Footer({ children }: { children: ReactNode }) {
  return (
    <footer className="border-t py-8">
      <Container className="space-y-2 text-center text-sm text-muted-foreground">{children}</Container>
    </footer>
  )
}
