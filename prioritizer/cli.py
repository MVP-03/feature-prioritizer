import click
from tabulate import tabulate
from prioritizer.scorer import load_features, rank, to_dataframe


@click.group()
def cli():
    """Feature prioritization using RICE or ICE scoring."""
    pass


@cli.command()
@click.argument("input_file", type=click.Path(exists=True))
@click.option("--framework", "-f", default="rice", type=click.Choice(["rice", "ice"]), help="Scoring framework")
@click.option("--top", default=None, type=int, help="Show only top N features")
@click.option("--output", "-o", default=None, help="Save results to CSV")
def score(input_file, framework, top, output):
    """Score and rank features from INPUT_FILE."""
    features = load_features(input_file, framework)
    ranked = rank(features, framework)

    if top:
        ranked = ranked[:top]

    df = to_dataframe(ranked, framework)

    click.echo(f"\nFramework: {framework.upper()}")
    click.echo(tabulate(df, headers="keys", tablefmt="rounded_outline", showindex=False))

    if output:
        df.to_csv(output, index=False)
        click.echo(f"\nSaved to {output}")
