import { screen, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { expect, it } from 'vitest'
import { ada, bob, renderApp, stubBackend } from '@/test/render'

const terms = { slug: 'terms', locale: 'en', title: 'Terms and conditions', content: '## Purpose\n\nHello.', updated_at: '2026-12-01T10:00:00Z' }

it('shows a legal page to a visitor, reached from the footer', async () => {
  stubBackend(null, () => terms)
  const router = renderApp('/')
  const footer = screen.getByRole('navigation', { name: 'Legal information' })
  expect(within(footer).getByRole('link', { name: 'Privacy policy' })).toHaveAttribute('href', '/privacy')
  expect(within(footer).getByRole('link', { name: 'Contact' })).toHaveAttribute('href', '/contact')
  await userEvent.click(within(footer).getByRole('link', { name: 'Terms and conditions' }))
  expect(router.state.location.pathname).toBe('/terms')
  expect(await screen.findByRole('heading', { name: 'Purpose' })).toBeInTheDocument()
})

it('lets an admin rewrite a page', async () => {
  const sent: unknown[] = []
  stubBackend(ada, (url, init) => {
    if (init?.method !== 'PUT') return url.startsWith('/api/legal/') ? terms : {}
    sent.push([url, JSON.parse(init.body as string)])
    return terms
  })
  renderApp('/admin/legal')
  const title = await screen.findByLabelText('Title')
  await userEvent.clear(title)
  await userEvent.type(title, 'Our terms')
  await userEvent.click(screen.getByRole('button', { name: 'Save' }))
  expect(await screen.findByRole('status')).toHaveTextContent('Saved')
  expect(sent).toEqual([['/api/admin/legal/terms/en', { title: 'Our terms', content: terms.content }]])
})

it('keeps the editor from somebody who is not an admin', async () => {
  stubBackend(bob)
  renderApp('/admin/legal')
  expect(await screen.findByRole('link', { name: 'Terms and conditions' })).toBeInTheDocument()
  expect(screen.queryByLabelText('Title')).not.toBeInTheDocument()
})
