import click

def validate_symbol(ctx, param, value):
    value = value.upper()
    if not value.isalnum():
        raise click.BadParameter("Symbol must be alphanumeric (e.g., BTCUSDT).")
    return value

def validate_side(ctx, param, value):
    value = value.upper()
    if value not in ['BUY', 'SELL']:
        raise click.BadParameter("Side must be BUY or SELL.")
    return value

def validate_order_type(ctx, param, value):
    value = value.upper()
    if value not in ['MARKET', 'LIMIT']:
        raise click.BadParameter("Order type must be MARKET or LIMIT.")
    return value

def validate_positive_float(ctx, param, value):
    if value is None:
        return value
    try:
        val = float(value)
        if val <= 0:
            raise ValueError
        return val
    except ValueError:
        raise click.BadParameter(f"{param.name} must be a positive number.")
