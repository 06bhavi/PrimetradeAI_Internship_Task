import typer
from typing import Optional
from colorama import init, Fore, Style

# Import validators and logic
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.orders import place_futures_order

# Initialize Typer App and Colorama
app = typer.Typer(
    help="Binance Futures Testnet CLI Trading Bot",
    add_completion=False, # Disable shell completion script logic for simplicity
    no_args_is_help=True  # Automatically show help if no arguments are passed
)
init(autoreset=True)

# Important: This callback forces Typer to recognize 'trade' as a named subcommand
# instead of making it the default anonymous command.
@app.callback()
def callback():
    pass

@app.command(name="trade")
def trade(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading pair symbol (e.g., BTCUSDT)"),
    side: str = typer.Option(..., "--side", "-d", help="Order Side (BUY/SELL)"),
    order_type: str = typer.Option(..., "--type", "-t", help="Order Type (MARKET/LIMIT)"),
    quantity: float = typer.Option(..., "--quantity", "-q", help="Order Quantity (e.g., 0.05)"),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="Order Price (Required for LIMIT orders)")
):
    """
    Places an order on the Binance Futures Testnet and prints formatted results.
    """
    # 1. Execute Validation Layer
    try:
        val_symbol = validate_symbol(symbol)
        val_side = validate_side(side)
        val_order_type = validate_order_type(order_type)
        val_quantity = validate_quantity(quantity)
        val_price = validate_price(price, val_order_type)
    except ValueError as e:
        # Catch validation errors, clean print without messy python tracebacks
        typer.secho(f"\n❌ Input Validation Error: {str(e)}\n", fg=typer.colors.RED, bold=True)
        raise typer.Exit(code=1)

    # 2. Print Clean Request Summary
    typer.echo("\n" + "="*45)
    typer.secho("📋 ORDER REQUEST SUMMARY", fg=typer.colors.CYAN, bold=True)
    typer.echo("="*45)
    typer.echo(f"  Symbol:   {Fore.YELLOW}{val_symbol}{Style.RESET_ALL}")
    # Color code BUY vs SELL
    side_color = Fore.GREEN if val_side == 'BUY' else Fore.RED
    typer.echo(f"  Side:     {side_color}{val_side}{Style.RESET_ALL}")
    typer.echo(f"  Type:     {Fore.YELLOW}{val_order_type}{Style.RESET_ALL}")
    typer.echo(f"  Quantity: {Fore.YELLOW}{val_quantity}{Style.RESET_ALL}")
    if val_order_type == "LIMIT":
        typer.echo(f"  Price:    {Fore.YELLOW}{val_price}{Style.RESET_ALL}")
    typer.echo("-" * 45 + "\n")

    # 3. Call core order execution
    typer.secho("⏳ Submitting order to Binance Testnet...", fg=typer.colors.MAGENTA)
    result = place_futures_order(
        symbol=val_symbol,
        side=val_side,
        order_type=val_order_type,
        quantity=val_quantity,
        price=val_price
    )

    # 4. Handle API Response and format to CLI
    typer.echo("\n" + "="*45)
    typer.secho("📝 ORDER RESPONSE DETAILS", fg=typer.colors.CYAN, bold=True)
    typer.echo("="*45)

    if result["success"]:
        data = result["data"]
        typer.secho("✅ SUCCESS: Order Placed Successfully!", fg=typer.colors.GREEN, bold=True)
        typer.echo(f"  Order ID:      {Fore.CYAN}{data['orderId']}{Style.RESET_ALL}")
        typer.echo(f"  Status:        {Fore.YELLOW}{data['status']}{Style.RESET_ALL}")
        typer.echo(f"  Executed Qty:  {Fore.YELLOW}{data['executedQty']}{Style.RESET_ALL}")
        typer.echo(f"  Avg. Price:    {Fore.YELLOW}{data['avgPrice']}{Style.RESET_ALL}")
    else:
        typer.secho("❌ FAILURE: Failed to place the order.", fg=typer.colors.RED, bold=True)
        typer.echo(f"  Reason: {Fore.RED}{result['error']}{Style.RESET_ALL}")
        
    typer.echo("="*45 + "\n")


if __name__ == "__main__":
    # Standard entry point runs the CLI explicitly
    app()
