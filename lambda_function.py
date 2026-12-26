import json
import math


def calculate(a: float, b: float, op: str) -> float:
    if op == "add":
        return a + b
    if op in ("sub", "subtract"):
        return a - b
    if op in ("mul", "multiply"):
        return a * b
    if op in ("div", "divide"):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    raise ValueError(f"Unsupported operation: {op}")


def lambda_handler(event, context):
    headers = {"Content-Type": "application/json"}
    try:
        body = event.get("body")
        if body is not None:
            params = json.loads(body)
        else:
            params = event.get("pathParameters") or event.get("queryStringParameters")

        if not isinstance(params, dict) or not {"a", "b", "op"} <= params.keys():
            raise ValueError("Expected parameters: a, b, op")

        if isinstance(params["a"], bool) or isinstance(params["b"], bool):
            raise ValueError("a and b must be numbers")
        a = float(params["a"])
        b = float(params["b"])
        if not math.isfinite(a) or not math.isfinite(b):
            raise ValueError("a and b must be finite numbers")

        op = params["op"]
        if not isinstance(op, str):
            raise ValueError("op must be a string")
        result = calculate(a, b, op)
        if not math.isfinite(result):
            raise ValueError("Result must be finite")
    except json.JSONDecodeError:
        return _error(headers, "Invalid JSON body")
    except (TypeError, OverflowError):
        return _error(headers, "a and b must be numbers")
    except ValueError as error:
        return _error(headers, str(error))

    return {
        "statusCode": 200,
        "headers": headers,
        "body": json.dumps({"a": a, "b": b, "op": op, "result": result}),
    }


def _error(headers, message):
    return {
        "statusCode": 400,
        "headers": headers,
        "body": json.dumps({"error": message}),
    }
