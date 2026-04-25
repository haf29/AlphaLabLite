import re
from dataclasses import dataclass


@dataclass
class Statement:
    var_name: str
    transform_name: str
    config_args: list[str]
    series_args: list[str]


_STATEMENT_PATTERN = re.compile(
    r"^\s*"
    r"(?P<var>[A-Za-z0-9_]+)"
    r"\s*=\s*"
    r"(?P<transform>[A-Za-z0-9_]+)"
    r"\{(?P<config>[^}]*)\}"
    r"\{(?P<series>[^}]*)\}"
    r"\s*$"
)


def _split_args(raw: str) -> list[str]:
    return [tok.strip() for tok in raw.split(",") if tok.strip()]


def parse(script: str) -> list[Statement]:
    statements = []
    for line_number, line in enumerate(script.splitlines(), start=1):
        line = line.strip()
        if not line:
            continue
        match = _STATEMENT_PATTERN.match(line)
        if not match:
            raise SyntaxError(f"Line {line_number}: cannot parse '{line}'")
        statements.append(
            Statement(
                var_name=match.group("var"),
                transform_name=match.group("transform"),
                config_args=_split_args(match.group("config")),
                series_args=_split_args(match.group("series")),
            )
        )
    return statements
