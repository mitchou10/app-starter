import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { api } from '@/lib/api'
import type { Language } from '@/i18n'

export const LEGAL_PAGES = ['terms', 'privacy', 'contact'] as const
export type LegalSlug = (typeof LEGAL_PAGES)[number]

export interface LegalDocument {
  slug: LegalSlug
  locale: Language
  title: string
  content: string
  updated_at: string
}

const key = (slug: LegalSlug, locale: Language) => ['legal', slug, locale] as const

export function useLegalDocument(slug: LegalSlug, locale: Language) {
  return useQuery({
    queryKey: key(slug, locale),
    queryFn: () => api<LegalDocument>(`/api/legal/${slug}/${locale}`),
  })
}

/** Admin: rewrite one page in one language. */
export function useSaveLegalDocument(slug: LegalSlug, locale: Language) {
  const client = useQueryClient()
  return useMutation({
    mutationFn: (json: { title: string; content: string }) =>
      api<LegalDocument>(`/api/admin/legal/${slug}/${locale}`, { method: 'PUT', json }),
    onSuccess: (document) => client.setQueryData(key(slug, locale), document),
  })
}
