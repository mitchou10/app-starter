import { expect, it } from 'vitest'
import en from './locales/pages/en.json'
import fr from './locales/pages/fr.json'

const keys = (node: object, prefix = ''): string[] =>
  Object.entries(node).flatMap(([key, value]) =>
    typeof value === 'string' ? [prefix + key] : keys(value as object, `${prefix}${key}.`),
  )

it('the page texts have the same keys in every language', () => {
  expect(keys(fr).sort()).toEqual(keys(en).sort())
})
