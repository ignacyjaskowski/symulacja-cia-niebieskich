from scipy.constants import G
import numpy as np
import math
import pygame
import tqdm
pygame.init()

print(G)

G *= 10 ** 8

tryb = input()


def pitagoras(ab):
    return math.sqrt(ab[0] * ab[0] + ab[1] * ab[1])

def acceleration(ciało_na_które_działa_siła, ciało_które_jest_tą_siłą):
    global r
    r = pitagoras(ciało_na_które_działa_siła['position'] - ciało_które_jest_tą_siłą['position'])
    F = G * ((ciało_na_które_działa_siła['mass'] * ciało_które_jest_tą_siłą['mass']) / (r + 1e-11) ** 2)

    a = F / ciało_na_które_działa_siła['mass']
    return (ciało_które_jest_tą_siłą['position'] - ciało_na_które_działa_siła['position']) / (r/a)



def draw():
    # screen.fill(black)
    for i in range(len(ciała_niebieskie)):
        pygame.draw.circle(screen, white, tuple(ciała_niebieskie[i]['position'] // 1000), 10)
    pygame.display.flip()

def step():
    global ciała_niebieskie
    for NrOfciało in range(len(ciała_niebieskie)):
        for NrOfciało2 in list(range(0, NrOfciało)) + list(range(NrOfciało + 1, len(ciała_niebieskie))):
            a = acceleration(ciała_niebieskie[NrOfciało], ciała_niebieskie[NrOfciało2])
            print(f"{NrOfciało=} {a=} v={ciała_niebieskie[NrOfciało]['next_step']}")
            ciała_niebieskie[NrOfciało]['next_step'] += a
            if NrOfciało == 1 and tryb == 'normal':
                print(r)

        ciała_niebieskie[NrOfciało]['position'] += ciała_niebieskie[NrOfciało]['next_step']


def tick():
    draw()
    step()

if tryb == 'normal':
    width = 1540
    height = 790
    white = (255, 255, 255)
    black = (0, 0, 0)
    x, y = input().split()
    x , y = float(x), float(y)
    ciała_niebieskie = [{'position': np.array([600000.0, 300000.0]), 'mass': 1000000000000000, 'next_step': np.array([0.0, 0.0])},
                        {'position': np.array([600000.0, 500000.0]), 'mass': 10000, 'next_step': np.array([x, y])}]
# ciała_niebieskie = [{'position': np.array([685000.0, 300000.0]), 'mass': 1000000000000000, 'next_step': np.array([0.0, -5000.0])},
#                     {'position': np.array([865000.0, 300000.0]), 'mass': 1000000000000000, 'next_step': np.array([0.0,  5000.0])},
#                     # {'position': np.array([300000.0, 600000.0]), 'mass': 10000, 'next_step': np.array([0.0, 0.0])}
#                     ]
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Symulacja')
    clock = pygame.time.Clock()
    fps = 60
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        tick()

        clock.tick(fps)
elif tryb == 'test':
    zakres_predkosci_poczotkowej = input().split()
    najlepszy_wynik = -1
    najlepsza_predkosc = [0,0]
    ile = 0
    start = pygame.time.get_ticks()
    for x in tqdm.tqdm(range(int(zakres_predkosci_poczotkowej[0]), int(zakres_predkosci_poczotkowej[2]) + 1)):
        for y in tqdm.tqdm(range(int(zakres_predkosci_poczotkowej[1]), int(zakres_predkosci_poczotkowej[3]) + 1)):
            ciała_niebieskie = [{'position': np.array([600000.0, 300000.0]), 'mass': 1000000000000000, 'next_step': np.array([0.0, 0.0])},
                                {'position': np.array([600000.0, 500000.0]), 'mass': 10000, 'next_step': np.array([float(x), float(y)])}]
            startowa_pozycja = np.array([600000.0, 500000.0])
            i = 0
            najwieksza_odleglosc = najmniejsza_odleglosc = 200000.0
            while (not np.allclose(ciała_niebieskie[1]['position'], startowa_pozycja) or i < 100) and i < 1000:
                step()
                najmniejsza_odleglosc, najwieksza_odleglosc = min(najmniejsza_odleglosc, r), max(najwieksza_odleglosc, r)
                i += 1
            if najwieksza_odleglosc - najmniejsza_odleglosc < najlepszy_wynik or najlepszy_wynik == -1:
                najlepszy_wynik = najwieksza_odleglosc - najmniejsza_odleglosc
                najlepsza_predkosc = [x, y] 
            ile += 1
            # if ile == 100:
            #     print(pygame.time.get_ticks() - start)
            #     pygame.quit()
                # raise False
    print(najlepszy_wynik, najlepsza_predkosc)