from parser import Statement


_SIGNATURES: dict[str, tuple[int, int]] = {
    "Fetch": (1, 0),
    "SimpleMovingAverage": (1, 1),
    "ExponentialMovingAverage": (1, 1),
    "RateOfChange": (1, 1),
    "CrossAbove": (0, 2),
    "ConstantSeries": (1, 1),
    "PortfolioSimulation": (1, 3),
}


def validate(statements: list[Statement]) -> None:
    defined_variables: set[str] = set()

    for index, stmt in enumerate(statements, start=1):
        signature = _SIGNATURES.get(stmt.transform_name)
        if signature is None:
            raise ValueError(
                f"Line {index}: unknown transformation '{stmt.transform_name}'"
            )

        expected_config_args, expected_series_args = signature

        if len(stmt.config_args) != expected_config_args:
            raise ValueError(
                f"Line {index}: transformation '{stmt.transform_name}' expects "
                f"{expected_config_args} config argument(s), got {len(stmt.config_args)}"
            )

        if len(stmt.series_args) != expected_series_args:
            raise ValueError(
                f"Line {index}: transformation '{stmt.transform_name}' expects "
                f"{expected_series_args} series argument(s), got {len(stmt.series_args)}"
            )

        if stmt.var_name in defined_variables:
            raise ValueError(
                f"Line {index}: variable '{stmt.var_name}' is already defined"
            )

        for series_name in stmt.series_args:
            if series_name not in defined_variables:
                raise ValueError(
                    f"Line {index}: variable '{series_name}' is not defined before use"
                )

        defined_variables.add(stmt.var_name)
