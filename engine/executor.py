import uuid
from parser import parse, Statement
from .validator import validate

import storage
import transformations


def execute(script: str) -> str:
    statements: list[Statement] = parse(script)
    validate(statements)

    env: dict[str, list[float]] = {}

    for stmt in statements:
        resolved_series = [env[name] for name in stmt.series_args]

        if stmt.transform_name == "Fetch":
            datasource = stmt.config_args[0]
            result_series = transformations.fetch(datasource)
        elif stmt.transform_name == "SimpleMovingAverage":
            window = stmt.config_args[0]
            a = resolved_series[0]
            result_series = transformations.simple_moving_average(int(window), a)
        elif stmt.transform_name == "ExponentialMovingAverage":
            alpha = stmt.config_args[0]
            a = resolved_series[0]
            result_series = transformations.exponential_moving_average(float(alpha), a)
        elif stmt.transform_name == "RateOfChange":
            period = stmt.config_args[0]
            a = resolved_series[0]
            result_series = transformations.rate_of_change(int(period), a)
        elif stmt.transform_name == "CrossAbove":
            a1, a2 = resolved_series
            result_series = transformations.cross_above(a1, a2)
        elif stmt.transform_name == "ConstantSeries":
            k = stmt.config_args[0]
            a = resolved_series[0]
            result_series = transformations.constant_series(float(k), a)
        elif stmt.transform_name == "PortfolioSimulation":
            balance = stmt.config_args[0]
            entry, exit_, price = resolved_series
            result_series = transformations.portfolio_simulation(float(balance), price, entry, exit_)
        else:
            raise ValueError(f"Unknown transformation: '{stmt.transform_name}'")

        env[stmt.var_name] = result_series

    script_id = str(uuid.uuid4())
    storage.save(script_id, env)
    return script_id


def view(script_id: str, var_names: list[str]) -> dict[str, list[float]]:
    env = storage.load(script_id)
    if env is None:
        raise KeyError(f"No script found with id '{script_id}'")
    return {name: env[name] for name in var_names}
