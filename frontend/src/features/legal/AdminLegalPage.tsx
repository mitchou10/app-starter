import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { Container } from '@/components/Container'
import { ErrorNotice } from '@/components/ErrorNotice'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Tabs, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Textarea } from '@/components/ui/textarea'
import { LANGUAGES, type Language } from '@/i18n'
import { useLanguage } from '@/i18n/useLanguage'
import { LEGAL_PAGES, useLegalDocument, useSaveLegalDocument, type LegalDocument, type LegalSlug } from './api'

/** Admin: rewrite the legal pages, one page and one language at a time. */
export function AdminLegalPage() {
  const { t } = useTranslation()
  const { current } = useLanguage()
  const [slug, setSlug] = useState<LegalSlug>('terms')
  const [locale, setLocale] = useState<Language>(current)
  const { data, error } = useLegalDocument(slug, locale)

  return (
    <Container className="max-w-3xl py-8">
      <h1 className="text-2xl font-semibold">{t('legal.admin.title')}</h1>
      <p className="mb-6 text-muted-foreground">{t('legal.admin.description')}</p>
      <div className="mb-6 flex flex-wrap justify-between gap-4">
        <Tabs value={slug} onValueChange={(next) => setSlug(next as LegalSlug)}>
          <TabsList>
            {LEGAL_PAGES.map((value) => (
              <TabsTrigger key={value} value={value}>
                {t(`legal.${value}`)}
              </TabsTrigger>
            ))}
          </TabsList>
        </Tabs>
        <Tabs value={locale} onValueChange={(next) => setLocale(next as Language)}>
          <TabsList>
            {LANGUAGES.map((value) => (
              <TabsTrigger key={value} value={value}>
                {t(`language.${value}`)}
              </TabsTrigger>
            ))}
          </TabsList>
        </Tabs>
      </div>
      <ErrorNotice error={error} />
      {/* Remounted for each page and language, so the fields start from it. */}
      {data && <Form key={`${slug}-${locale}`} document={data} />}
    </Container>
  )
}

function Form({ document }: { document: LegalDocument }) {
  const { t } = useTranslation()
  const [title, setTitle] = useState(document.title)
  const [content, setContent] = useState(document.content)
  const save = useSaveLegalDocument(document.slug, document.locale)

  function edit(set: (value: string) => void, value: string) {
    set(value)
    save.reset() // "Saved" is no longer true
  }

  return (
    <form
      className="grid gap-4"
      onSubmit={(event) => {
        event.preventDefault()
        save.mutate({ title, content })
      }}
    >
      <div className="grid gap-2">
        <Label htmlFor="legal-title">{t('legal.admin.pageTitle')}</Label>
        <Input id="legal-title" required maxLength={200} value={title} onChange={(event) => edit(setTitle, event.target.value)} />
      </div>
      <div className="grid gap-2">
        <Label htmlFor="legal-content">{t('legal.admin.content')}</Label>
        <Textarea id="legal-content" required rows={20} value={content} onChange={(event) => edit(setContent, event.target.value)} />
        <p className="text-sm text-muted-foreground">{t('legal.admin.markdown')}</p>
      </div>
      <ErrorNotice error={save.error} />
      <div className="flex items-center justify-end gap-3">
        {save.isSuccess && (
          <p role="status" className="text-sm text-muted-foreground">
            {t('legal.admin.saved')}
          </p>
        )}
        <Button type="submit" disabled={save.isPending || !title.trim() || !content.trim()}>
          {t('legal.admin.save')}
        </Button>
      </div>
    </form>
  )
}
