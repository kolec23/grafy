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
from tkinter import filedialog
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
ostrzenie_var = StringVar()
ostrzenie_var.set("")
ostrzeniaLabel=ttk.Label(ramka, textvariable=ostrzenie_var, foreground='red')
ostrzeniaLabel.grid(row=4, columnspan=3)
#obsluga menu i tworzenie menu
def eksportuj():
    tekst=""
    file=filedialog.asksaveasfile(filetypes=[("plik tekstowy", "*.txt")],  defaultextension="*.txt")
    tekst=str(len(G.nodes))+" "+str(len(G.edges))+"\n"
    file.writelines(tekst) #ilosc wierzcholkow i ilosc krawedzi
    #wypisanie wierzcholkow
    for i in G.nodes:
        file.writelines(i+"\n")
    #wypisanych krawedzi
    for a,b in G.edges:
        file.writelines(a+" "+b+"\n")
    file.close()

#dokonczyc import
def importuj():
    ostrzenie_var.set( "")
    file=filedialog.askopenfilename(filetypes=[("plik tekstowy", "*.txt")], defaultextension="*.txt")
    if file != "":
        G.clear()
        ComboA['values']=""
        ComboB['values']=""
        try:
            with open(file, "r") as plik:
                linia=plik.readline().split(" ")
                wierzcholki=linia[0]
                krawedzie=linia[1]
                for i in range(0, int(wierzcholki)):
                    linia=plik.readline().rstrip("\n")
                    G.add_node(linia)
                for i in range(0, int(krawedzie)):
                    linia=plik.readline().rstrip("\n").split(" ")
                    a=linia[0]
                    b=linia[1]
                    G.add_edge(a, b)
                list=[i for i in G.nodes]
                ComboA['values']=list
                ComboB['values']=list
        except Exception as ex:
            ostrzenie_var.set("Podany plik ma zły format nie możemy zaimportowac pliku")
            
menu=Menu(okno)
okno.config(menu=menu)
opcje=Menu(menu)
menu.add_cascade(label="opcje", menu=opcje)
menuImportuj=opcje.add_command(label="importuj", command=importuj)
menuEksportuj=opcje.add_command(label="eksportuj", command=eksportuj)
opcje.add_separator()
opcje.add_command(label="Zamknij", command=okno.quit)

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
