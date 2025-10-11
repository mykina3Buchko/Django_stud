from django.shortcuts import render
from django.http import HttpRequest,HttpResponse

def main (request: HttpRequest) ->HttpResponse:
    jmeno = "Karel"
    barva = "černa"
    čisla = ["1,2,3,4,5,6,7,8"]
    



def t1 (request: HttpRequest) ->HttpResponse:
    return HttpResponse("Ahoj")

# def article_main(request: HttpRequest) -> HttpResponse:
#     return HttpResponse("Tohle je hlavni article.")

def article_main(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Tohle je hlavni article.")

def article(request: HttpRequest,article_id: int) -> HttpResponse:
    return HttpResponse(f"Tohle je clanek c.{article_id}")

def article(request: HttpRequest,article_id: int,name: str = '') -> HttpResponse:
    return HttpResponse(
        "Tohle je clanek c.{}. {}".format(article_id, "Nazev tohoto clanku je: {}".format(
            name) if name else "Tenhle clanek nema nazev."
        ))