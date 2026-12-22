import { useTranslation } from 'react-i18next'
import { Outlet } from 'react-router'
import { APP_NAME } from '@/appName'
import { AuthButton } from '@/components/AuthButton'
import { LanguageSwitcher } from '@/components/LanguageSwitcher'
import { Footer } from '@/features/landing/Footer'
import { Header } from '@/features/landing/Header'
import { LegalLinks } from '@/features/legal/LegalLinks'
import { NAV } from './nav'
import { ScrollToHash } from './ScrollToHash'

/** What every page shares: header, footer and the place where the page goes. */
export function RootLayout() {
  const { t } = useTranslation()

  return (
    <>
      <ScrollToHash />
      <Header brand={APP_NAME} nav={NAV.map(({ key, to }) => ({ label: t(`nav.${key}`), to }))}>
        <LanguageSwitcher />
        <AuthButton />
      </Header>
      <main>
        <Outlet />
      </main>
      <Footer>
        <LegalLinks />
        <p>{t('footer', { year: new Date().getFullYear() })}</p>
      </Footer>
    </>
  )
}
