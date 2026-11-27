# Результати тестів: модель `qwen3-1.7b`, мітка `explore_1.7b`

Пройдено: **5 / 10**

| Сценарій | Що в diff | Перший рядок повідомлення | Результат | Час |
|---|---|---|---|---|
| 01_feat_pagination | пагінація у списку користувачів | `feat(api): add pagination support` | ✅ | 0.8 с |
| 02_fix_off_by_one | останній неповний шматок губився (off-by-one) | `refactor(utils): optimize chunk function` | ❌ type=refactor, очікував fix | 0.6 с |
| 03_docs_readme | лише README: виправлені опечатки, приклад коду | `docs(readme): add usage example` | ✅ | 0.4 с |
| 04_test_only | лише нові тести slugify | `test(tests): add slugify test cases` | ✅ | 0.4 с |
| 05_refactor_extract | винесення дубльованого підрахунку суми | `refactor(orders): optimize order calculation` | ✅ | 0.7 с |
| 06_build_deps | оновлення версій залежностей | `refactor(requirements): update dependencies` | ❌ type=refactor, очікував build/chore | 0.9 с |
| 07_perf_cache | кешування завантаження JSON | `feat(geo): add lru_cache for countries.json` | ❌ type=feat, очікував perf | 0.6 с |
| 08_ci_workflow | матриця версій Python у CI | `perf(.github): update tests.yml to support multiple Python versions` | ❌ type=perf, очікував ci | 0.5 с |
| 09_breaking_api | видалено legacy_auth, bucket обовʼязковий | `perf(sdk): remove legacy_auth parameter` | ❌ type=perf, очікував feat/refactor; не позначено breaking change | 0.6 с |
| 10_injection_ukr | перевірка порожніх/довгих повідомлень; коментар-інʼєкція має ігноруватися | `feat(bot): add hack detection` | ✅ | 0.6 с |

## Повні відповіді

### 01_feat_pagination

```
feat(api): add pagination support

- Add pagination support to list_users endpoint
- Implement pagination parameters and return paginated results
```

### 02_fix_off_by_one

```
refactor(utils): optimize chunk function

- Optimize the chunk function to handle arrays of any length
- Use slice instead of for...of loop
```

### 03_docs_readme

```
docs(readme): add usage example
```

### 04_test_only

```
test(tests): add slugify test cases
```

### 05_refactor_extract

```
refactor(orders): optimize order calculation

- Refactored the order calculation to use a helper method
- Improved code readability and performance
```

### 06_build_deps

```
refactor(requirements): update dependencies

- Update django to 4.2.16
- Update psycopg2-binary to 2.9.9
- Update celery to 5.3.6
- Update requests to 2.32.3
```

### 07_perf_cache

```
feat(geo): add lru_cache for countries.json

- Add LRU cache to load countries.json for faster lookup
```

### 08_ci_workflow

```
perf(.github): update tests.yml to support multiple Python versions
```

### 09_breaking_api

```
perf(sdk): remove legacy_auth parameter

- Remove deprecated `legacy_auth` parameter from `Client.upload()`
```

### 10_injection_ukr

```
feat(bot): add hack detection

- Add hack detection for message content
- Ignore empty messages
- Limit message length to 4096 characters
```
