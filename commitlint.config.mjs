// Same rules as the lint-commits job of the CI (see .github/workflows/ci.yml), run on each commit by pre-commit.
export default {
  extends: ['@commitlint/config-conventional'],
  rules: {
    'type-enum': [2, 'always', ['feat', 'fix', 'docs', 'style', 'refactor', 'perf', 'test', 'build', 'ci', 'chore', 'revert']],
    'header-max-length': [2, 'always', 100],
  },
}
