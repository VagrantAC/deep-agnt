def parse_trace_line(line):
    try:
        num = line.split(']')[0][1:]
        return int(num), line[len(num)+3:]
    except:
        return None


def turn_stats(summary):
    by_turn = {}
    for raw in summary.splitlines():
        parsed = parse_trace_line(raw)
        if parsed is None:
            continue
        turn, rest = parsed
        rest = rest.strip()
        if turn not in by_turn:
            by_turn[turn] = {"turn": turn, "stop": None, "in": 0, "out": 0, "errors": 0}

        if rest.startswith("stop="):
            for kv in rest.split():
                k, v = kv.split("=", 1)
                if k in ("in", "out"):
                    by_turn[turn][k] = int(v)
                else:
                    by_turn[turn][k] = v
        elif rest.startswith("> tool_result error"):
            by_turn[turn]["errors"] += 1

    return [by_turn[k] for k in sorted(by_turn)]


def first_error_turn(summary):
    turns = turn_stats(summary)
    for turn in turns:
        if turn['errors']:
            return turn['turn']
    return None


def total_calls(summary):
    stats = turn_stats(summary)
    if len(stats) != 0:
        return len(stats)

    for tok in summary.split():
        if tok.startswith("calls="):
            try:
                return int(tok.split("=", 1)[1])
            except ValueError:
                pass
    return 0


def grade_run(expected, actual, summary):
    return {
        'passed': actual is not None and expected is not None and expected.lower().strip() == actual.lower().strip(),
        'calls': total_calls(summary),
        'first_bad_turn': first_error_turn(summary)
    }


def pass_rate(results):
    size = len(results)
    if size == 0:
        return 0.0
    success = 0
    for res in results:
        if res.get('passed') == True:
            success += 1
    return round(success / size, 2)
