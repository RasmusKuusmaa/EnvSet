import click
import os 
import shutil 
from pathlib import Path

def get_templates_dir():
    return Path(__file__).parent / 'templates'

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

    template_path = get_templates_dir() / template

    if not template_path.exists():
        click.echo(f"Error: Template '{template}' not found", err=True)
        return
    
    project_path = Path.cwd() / project_name

    if project_path.exists():
        click.echo(f"Error: Directory '{project_name}' already exists!", err=True)
        return
    
    shutil.copytree(template_path, project_path)
    
    template_json = project_path / 'template.json'
    
    if template_json.exists():
        template_json.unlink()
        
    click.echo(f"Project '{project_name}' created succcessfully")
    

@cli.command()
def list():
    """list available templates"""
    click.echo("available templates:")
    click.echo(" - python")

if __name__ == '__main__':
    cli()


