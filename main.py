import click


@click.group()
def cli():
    "EnvSet"
    pass

@cli.command()
@click.argument('project_name')
@click.option('--template', '-t', default='python', help='Template to use')
def init(project_name, template):
    """Initialize a new project from a template"""
    click.echo(f"Createing project '{project_name}' using template '{template}'")

@cli.command()
def list():
    """list available templates"""
    click.echo("available templates:")
    click.echo(" - python")

if __name__ == '__main__':
    cli()