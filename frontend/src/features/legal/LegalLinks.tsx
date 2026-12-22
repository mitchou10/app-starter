import { useTranslation } from 'react-i18next'
import { Link } from 'react-router'
import { LEGAL_PAGES } from './api'

/** The links every footer carries. */
export function LegalLinks() {
  const { t } = useTranslation()

  return (
    <nav aria-label={t('legal.nav')} className="flex flex-wrap justify-center gap-x-4 gap-y-1">
      {LEGAL_PAGES.map((slug) => (
        <Link key={slug} to={`/${slug}`} className="hover:text-foreground hover:underline">
          {t(`legal.${slug}`)}
        </Link>
      ))}
    </nav>
  )
}
