#!/usr/bin/env python3
"""mktest.py - write test.sno for one exercism/snobol4 practice exercise.

The track's generator is bin/mktest.sno.  This is its Python twin and writes the same file: keep the two in step.

Usage:  bin/mktest.py SPECS_DIR EXERCISE_DIR

SPECS_DIR is a clone of exercism/problem-specifications.  The cases come from
SPECS_DIR/exercises/<slug>/canonical-data.json, where <slug> is the last part of EXERCISE_DIR.  A case whose uuid is
include = false in EXERCISE_DIR/.meta/tests.toml, or that a later case reimplements, is left out.  The result is
written to EXERCISE_DIR/test.sno.

Expected values become SNOBOL4 literals: true and false become 1 and 0, null becomes '', {"error": msg} becomes msg,
a list is joined with ';', a {properties, children} tree becomes (KEY[value]...child...), and newline, return and tab
become char(10), char(13) and char(9) concatenations.  Numbers are written as they are in the JSON.  Any other value
stops the program, as it does in mktest.sno.
"""
import json
import os
import sys

CONTROL_CODES = {"\n": 10, "\r": 13, "\t": 9}
TYPE_NAMES = {dict: "JSON_OBJECT", list: "JSON_ARRAY"}


class Number(str):
    """A JSON number, kept as the text it was written as."""


def stop(message):
    sys.stderr.write(f"mktest.py: {message}\n")
    sys.exit(1)


def type_name(value):
    return TYPE_NAMES.get(type(value), type(value).__name__.upper())


def quote(text):
    """text in single quotes, or in double quotes when it holds a single quote but no double quote."""
    mark = "'" if '"' in text or "'" not in text else '"'
    if mark in text:
        stop(f"cannot quote {text}")
    return mark + "".join(f"{mark} char({CONTROL_CODES[c]}) {mark}" if c in CONTROL_CODES else c for c in text) + mark


def number(value):
    """A number with a fraction or exponent but no fractional part is written as an integer."""
    if not any(c in value for c in ".eE"):
        return str(value)
    real = float(value)
    return str(int(real)) if real == int(real) else str(value)


def tree(node):
    """A {properties, children} object (sgf-parsing) as (KEY[value]...child...)."""
    properties = "".join(key + "".join(f"[{v}]" for v in values) for key, values in node["properties"].items())
    return "(" + properties + "".join(tree(child) for child in node["children"]) + ")"


def list_item(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, str):
        return str(value)
    stop(f"cannot render a {type_name(value)} in a list")


def render(value):
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, Number):
        return number(value)
    if value is None:
        value = ""
    if isinstance(value, dict) and set(value) == {"error"}:
        value = value["error"]
    if isinstance(value, dict) and set(value) == {"properties", "children"}:
        value = tree(value)
    if isinstance(value, str):
        return quote(value)
    if isinstance(value, list):
        return quote(";".join(list_item(item) for item in value))
    stop(f"cannot render a {type_name(value)}")


def fold(line):
    """CSNOBOL4 reads at most 1024 bytes of a source line.  A longer statement is split into '+' continuation lines
    about 100 characters apart: inside a literal by closing it and reopening it on the next line (SNOBOL4
    concatenates the two), outside at a blank.  A UTF-8 character counts once and is never split."""
    if len(line.encode()) <= 1024 or not line.startswith(" "):
        return line
    out, mark, run = [], "", 0
    for character in line:
        if run >= 100 and (mark or character == " "):
            out.append(mark + "\n+" + (" " + mark if mark else ""))
            run = 0
        out.append(character)
        run += 1
        if mark:
            mark = "" if character == mark else mark
        elif character in "'\"":
            mark = character
    return "".join(out)


def flatten(cases, case_list, superseded):
    """Append the cases of a list, and of its nested groups, to case_list; note every uuid a case reimplements."""
    for item in cases:
        if "cases" in item:
            flatten(item["cases"], case_list, superseded)
            continue
        case_list.append(item)
        if "reimplements" in item:
            superseded.add(item["reimplements"])


def read(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.read()
    except OSError:
        stop(f"cannot read {path}")


def main(arguments):
    if len(arguments) < 2 or not arguments[0] or not arguments[1]:
        sys.stderr.write("Usage: mktest.py SPECS_DIR EXERCISE_DIR\n")
        sys.exit(2)
    specs_dir, exercise_dir = arguments[0], arguments[1].rstrip("/")
    slug = os.path.basename(exercise_dir)

    json_path = f"{specs_dir}/exercises/{slug}/canonical-data.json"
    try:
        canonical = json.loads(read(json_path), parse_int=Number, parse_float=Number)
    except ValueError:
        stop(f"{json_path} is not JSON")

    excluded, uuid = set(), None
    for toml_line in read(f"{exercise_dir}/.meta/tests.toml").split("\n"):
        if toml_line.startswith("[") and "]" in toml_line:
            uuid = toml_line[1:toml_line.index("]")]
        elif toml_line.startswith("include = false"):
            excluded.add(uuid)

    case_list, superseded = [], set()
    flatten(canonical["cases"], case_list, superseded)
    cases = [case for case in case_list if case["uuid"] not in excluded and case["uuid"] not in superseded]
    test_numbers = " ".join(str(i) for i in range(1, len(cases) + 1))

    lines = ["-include 'bq.sno'"]
    lines += [f"-include 'lib/{name}.sno'" for name in ("inhale", "whereami", "cmprep", "nextword", "listtests")]
    lines += [
        " pass.count = 0",
        " fail.count = 0",
        " test.count = 0",
        f" corecode = inhale('./{slug}.sno') :s(file.exists)",
        f" output = 'file ./{slug}.sno not found' :(end)",
        "file.exists",
        " codeblock = corecode '; :(test.after)'",
        " compiled = code(codeblock)",
        " testlist = host(0)",
        ' testlist pos(0) "-list" rpos(0) :f(test.numbers)',
        " listtests()",
        " :(end)",
        "test.numbers",
        " ident(testlist) :f(test.loop)",
        f" testlist = '{test_numbers}'",
        "test.loop",
        " testitem = nextword(testlist)",
        " testno = testitem<1>",
        " :($('test.' testno))",
        "test.after",
        " output = cmprep(description, result, expected)",
        " ident(testitem<2>) :s(tests.done)",
        " testlist = testitem<2>",
        " :(test.loop)",
    ]
    for index, case in enumerate(cases, 1):
        lines += [
            f"test.{index}",
            f"*#{index}. {case['description']}",
            f" description = {render(case['description'])}",
            f" expected = {render(case['expected'])}",
            f" property = {render(case['property'])}",
        ]
        for key, value in case["input"].items():
            if isinstance(value, dict):
                lines += [f" input.{key}.{field} = {render(item)}" for field, item in value.items()]
            else:
                lines.append(f" input.{key} = {render(value)}")
        lines += [" :<compiled>", " :(test.after)", f"test.{index}.end"]
    lines += [
        "tests.done",
        ' output = test.count " tests. " pass.count " passes, " fail.count " failures."',
        " &CODE = fail.count",
        "END",
    ]

    test_path = f"{exercise_dir}/test.sno"
    try:
        with open(test_path, "w", encoding="utf-8") as file:
            file.write("".join(fold(line) + "\n" for line in lines))
    except OSError:
        stop(f"cannot write {test_path}")
    print(f"{slug}: {len(cases)} cases")


if __name__ == "__main__":
    main(sys.argv[1:])
