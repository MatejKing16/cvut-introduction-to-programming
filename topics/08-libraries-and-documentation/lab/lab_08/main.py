import click
from pathlib import Path


@click.group()
def cli():
    pass


@cli.command(name="greet")
@click.option("--name",type=click.STRING,default="World",
              help="the person to greed")
@click.option("--count" ,type=click.IntRange(min=1),default=1,
              help="count")
@click.option("--language",type=click.Choice(["cs","en"]),default="en",
              help="cs or en")
@click.option("--loud",is_flag=True,default =False, 
              help="Upper (True) or small (False)")

def make_greeting(name: str = "name", language: str = "en", loud: bool = False, count: int = 1):
    """Vytvoří text pozdravu.

    Parametry:
        name: Jméno osoby, kterou zdravíme.
        language: Jazyk pozdravu; přípustné hodnoty jsou 'cs' a 'en'.
        loud: Pokud je True, převede pozdrav na velká písmena.

    Návratová hodnota:
        Řetězec s vytvořeným pozdravem.
    """
    # Nastavení jazyka a rutina

    for i in range(count):
    
        if language == "cs":
            greed = "Ahoj, "+ name 
            
            # Velikost pismen
            if loud == True:
                print(greed.upper())
                
            elif loud == False:
                print(greed)
                
            else:
                raise "Invalid loud"



        elif language == "en":
            greed = "hello, "+ name 
                    
            # Velikost pismen
            if loud == True:
                print(greed.upper())
                
            elif loud == False:
                print(greed)

            else:
                raise "Invalid loud"    

        else:
            raise "Language error"
            

@cli.command(name="add")
@click.argument("num1", type=int,default=1,
              help="first number")
@click.argument("num2", type=int,default=1,
              help="second number")

def add_numbers(num1: float | int=1, num2: float | int=3):
    """sečte dvě pozitivná čisla dohromady"""
    print( num1 + num2)



@cli.command(name="stats")
@click.argument("INPUT", type=click.File("r", encoding="utf-8"))
@click.option(
    "--output",
    type=click.Path(dir_okay=False, path_type=Path),
    default=None,
    help="Soubor pro uložení výsledku.",)

def stats(INPUT):
    """Čtení souboru"""
    




if __name__ == "__main__":
    cli()