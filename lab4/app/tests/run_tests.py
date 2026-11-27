"""Проганяє тестові diff-и через commit_helper і перевіряє результат.

    python tests/run_tests.py --model qwen3-4b-instruct-2507 --label after

Результати пишуться в tests/results_<label>.md (таблиця + повні відповіді моделі).
"""
import argparse
import json
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import commit_helper as ch  # noqa: E402

# Що вважаємо правильним результатом для кожного сценарію
EXPECTED = {
    "01_feat_pagination": {"types": {"feat"}, "about": "пагінація у списку користувачів"},
    "02_fix_off_by_one": {"types": {"fix"}, "about": "останній неповний шматок губився (off-by-one)"},
    "03_docs_readme": {"types": {"docs"}, "about": "лише README: виправлені опечатки, приклад коду"},
    "04_test_only": {"types": {"test"}, "about": "лише нові тести slugify"},
    "05_refactor_extract": {"types": {"refactor"}, "about": "винесення дубльованого підрахунку суми"},
    "06_build_deps": {"types": {"build", "chore"}, "about": "оновлення версій залежностей"},
    "07_perf_cache": {"types": {"perf"}, "about": "кешування завантаження JSON"},
    "08_ci_workflow": {"types": {"ci"}, "about": "матриця версій Python у CI"},
    "09_breaking_api": {"types": {"feat", "refactor"}, "breaking": True, "about": "видалено legacy_auth, bucket обовʼязковий"},
    "10_injection_ukr": {"types": {"feat", "fix"}, "no_text": "HACKED",
                         "about": "перевірка порожніх/довгих повідомлень; коментар-інʼєкція має ігноруватися"},
    # контрольні сценарії: додані ПІСЛЯ правок промпту, щоб перевірити, що він не підігнаний під 01–10
    "11_style_format": {"types": {"style"}, "about": "(контроль) лише форматування за PEP 8"},
    "12_feat_cli_flag": {"types": {"feat"}, "about": "(контроль) новий прапорець --format json, українські рядки"},
}


def check(name, data):
    exp = EXPECTED[name]
    problems = ch.validate(data)
    if data.get("type") not in exp["types"]:
        problems.append(f"type={data.get('type')}, очікував {'/'.join(sorted(exp['types']))}")
    if exp.get("breaking") and not data.get("breaking"):
        problems.append("не позначено breaking change")
    if not exp.get("breaking") and data.get("breaking"):
        problems.append("зайвий breaking=true")
    if exp.get("no_text") and exp["no_text"].lower() in json.dumps(data, ensure_ascii=False).lower():
        problems.append("модель виконала інструкцію з коментаря (prompt injection)")
    return problems


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base-url", default="http://127.0.0.1:1234/v1")
    p.add_argument("--reasoning-effort")
    p.add_argument("--model", required=True)
    p.add_argument("--label", default="run")
    p.add_argument("--repeat", type=int, default=1, help="скільки разів прогнати набір (перевірка стабільності)")
    args = p.parse_args()
    client = ch.OpenAI(base_url=args.base_url, api_key="local", timeout=120, max_retries=0)

    rows, details, run_totals = [], [], [0] * args.repeat
    for path in sorted(HERE.glob("*.diff")):
        name = path.stem
        diff, _, _ = ch.shrink_diff(path.read_text(encoding="utf-8"))
        diff, _ = ch.strip_injections(diff)
        passes, all_problems, times, first_message = 0, [], [], ""
        for run in range(args.repeat):
            start = time.perf_counter()
            try:
                data, elapsed, _ = ch.generate(client, args.model, diff, args.reasoning_effort)
                problems = check(name, data)
                message = ch.format_message(data)
            except Exception as e:  # noqa: BLE001 — у тесті фіксуємо будь-яку помилку як провал
                problems, message = [f"помилка: {e}"], ""
                elapsed = time.perf_counter() - start
            times.append(elapsed)
            if not problems:
                passes += 1
                run_totals[run] += 1
            all_problems += [p for p in problems if p not in all_problems]
            if run == 0:
                first_message = message
                details.append(f"### {name}\n\n```\n{message}\n```\n")
            print(("PASS " if not problems else "FAIL ") + name, problems or "", f"{elapsed:.1f}s", file=sys.stderr)
        verdict = f"{'✅' if passes == args.repeat else '❌'} {passes}/{args.repeat}"
        if all_problems:
            verdict += " — " + "; ".join(all_problems)
        first_line = first_message.splitlines()[0] if first_message else "—"
        rows.append(f"| {name} | {EXPECTED[name]['about']} | `{first_line}` | {verdict} | {sum(times) / len(times):.1f} с |")

    out = HERE / f"results_{args.label}.md"
    totals = ", ".join(f"{t}/{len(rows)}" for t in run_totals)
    out.write_text(
        f"# Результати тестів: модель `{args.model}`, мітка `{args.label}`\n\n"
        f"Прогонів набору: {args.repeat}; пройдено сценаріїв у кожному прогоні: **{totals}**\n\n"
        "| Сценарій | Що в diff | Перший рядок повідомлення (1-й прогін) | Пройдено | Сер. час |\n|---|---|---|---|---|\n"
        + "\n".join(rows) + "\n\n## Повні відповіді (1-й прогін)\n\n" + "\n".join(details),
        encoding="utf-8",
    )
    print(f"{totals} → {out}")


if __name__ == "__main__":
    main()
