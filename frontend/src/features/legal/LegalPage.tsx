import { useTranslation } from 'react-i18next'
import Markdown from 'react-markdown'
import { Container } from '@/components/Container'
import { ErrorNotice } from '@/components/ErrorNotice'
import { formatDate } from '@/features/feedback/format'
import { useLanguage } from '@/i18n/useLanguage'
import { useLegalDocument, type LegalSlug } from './api'

const PROSE =
  'mt-8 space-y-4 [&_a]:underline [&_h2]:pt-4 [&_h2]:text-xl [&_h2]:font-semibold [&_h3]:font-semibold [&_ol]:list-decimal [&_ol]:pl-6 [&_ul]:list-disc [&_ul]:pl-6'

/** The terms of use or the privacy policy, in the language in use. Public. */
export function LegalPage({ slug }: { slug: LegalSlug }) {
  const { t, i18n } = useTranslation()
  const { current } = useLanguage()
  const { data, error } = useLegalDocument(slug, current)

  return (
    <Container className="max-w-3xl py-12">
      <ErrorNotice error={error} />
      {data && (
        <article>
          <h1 className="text-3xl font-semibold">{data.title}</h1>
          <p className="mt-2 text-sm text-muted-foreground">
            {t('legal.updatedAt', { date: formatDate(data.updated_at, i18n.language) })}
          </p>
          {/* react-markdown ignores raw HTML: what an admin writes cannot inject any. */}
          <div className={PROSE}>
            <Markdown>{data.content}</Markdown>
          </div>
        </article>
      )}
    </Container>
  )
}
