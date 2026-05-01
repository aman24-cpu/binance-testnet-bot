import click
import sys
from bot.client import get_testnet_client
from bot.orders import place_order
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_positive_float

@click.command()
@click.option('--symbol', required=True, callback=validate_symbol, help='Trading symbol (e.g., BTCUSDT)')
@click.option('--side', required=True, callback=validate_side, help='Order side (BUY or SELL)')
@click.option('--type', 'order_type', required=True, callback=validate_order_type, help='Order type (MARKET or LIMIT)')
@click.option('--quantity', required=True, callback=validate_positive_float, help='Quantity to trade')
@click.option('--price', callback=validate_positive_float, help='Price (required for LIMIT orders)')
def main(symbol, side, order_type, quantity, price):
    """Binance Futures Testnet Trading Bot"""
    
    click.echo("--- Order Request Summary ---")
    click.echo(f"Symbol:   {symbol}")
    click.echo(f"Side:     {side}")
    click.echo(f"Type:     {order_type}")
    click.echo(f"Quantity: {quantity}")
    if price:
        click.echo(f"Price:    {price}")
    click.echo("-----------------------------")

    if order_type == 'LIMIT' and price is None:
        click.secho("Error: LIMIT orders require a price.", fg="red")
        sys.exit(1)

    try:
        # Initialize client
        client = get_testnet_client()
        
        # Place order
        response = place_order(
            client=client,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        
        click.secho("\n--- Order Response Details ---", fg="green")
        click.echo(f"Status:       {response.get('status', 'UNKNOWN')}")
        click.echo(f"Order ID:     {response.get('orderId', 'N/A')}")
        click.echo(f"Executed Qty: {response.get('executedQty', '0')}")
        avg_price = response.get('avgPrice')
        if avg_price and float(avg_price) > 0:
            click.echo(f"Avg Price:    {avg_price}")
        
        click.secho("\nSUCCESS: Order placed successfully.", fg="green", bold=True)
        
    except ValueError as e:
        click.secho(f"\nConfiguration Error: {e}", fg="red")
        sys.exit(1)
    except Exception as e:
        click.secho(f"\nFAILURE: Order could not be placed.", fg="red", bold=True)
        click.secho(f"Details: {e}", fg="red")
        sys.exit(1)

if __name__ == '__main__':
    main()
