#kod dziala z numpy 1.26.4
#kode work with numpy 1.26.4
import networkx as nx
import numpy as np
import matplotlib.pylab as plt
import matplotlib.colors  as colors
from matplotlib.patches import FancyArrowPatch, Circle
from networkx.algorithms import  approximation as nalg
from tkinter import *
from tkinter import ttk 
#obsluga grafu
G=nx.Graph()

def wyswietl(g):
    plt.clf()
    plt.rcParams["figure.figsize"] = (3,2.3)  # rozmiar x i y wykresów w calach
    plt.rcParams["figure.dpi"] = 120   
    nx.draw_networkx(G,node_size=100,font_size=8,font_color='red',font_weight='bold')
    plt.axis("off")
    plt.show()

#layout okna
okno=Tk()
okno.title("Kreator Grafów")
okno.geometry("400x200")
ramka=ttk.Frame(okno, width=1000, height=1000)
ramka.grid()
ttk.Label(ramka, text="wierzcholek").grid(row=0, column=0)
textBoxWierzcholek=ttk.Entry(ramka,width=10)
textBoxWierzcholek.grid(row=0, column=1)
buttonNowyWierzcholek=ttk.Button(ramka, width=20,text="dodaj Wierzcholek")
buttonNowyWierzcholek.grid(row=0, column=2)
ttk.Label(ramka, text="krawedz").grid(row=1, column=0)
list=[i for i in G.nodes]
ComboA=ttk.Combobox(ramka, values=list, width=10)
ComboA.grid(row=1,column=1)
ComboB=ttk.Combobox(ramka, values=list, width=10)
ComboB.grid(row=1,column=2)
buttonNowaKrawedz=ttk.Button(ramka,text="dodaj Krawedz", width=20)
buttonNowaKrawedz.grid(row=2,column=0, columnspan=3)
buttonPokaz=ttk.Button(ramka, text="Wyswietl", width=40)
buttonPokaz.grid(row=3, columnspan=3)
#zdarzenia
def dodajWierzcholek(event):
    wierzcholek=textBoxWierzcholek.get()
    G.add_node(wierzcholek)
    list=[i for i in G.nodes]
    ComboA['values']=list
    ComboB['values']=list

def dodajKrawedz(event):
    wierzcholekA=ComboA.get()
    wierzcholekB=ComboB.get()
    if wierzcholekA !="" and wierzcholekB !="":
        G.add_edge(wierzcholekA, wierzcholekB)

def pokaz(event):
    wyswietl(G)

buttonNowyWierzcholek.bind("<Button-1>", dodajWierzcholek)
buttonNowaKrawedz.bind("<Button-1>", dodajKrawedz)
buttonPokaz.bind("<Button-1>", pokaz)

okno.mainloop()

