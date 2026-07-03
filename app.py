from models.restaurante import Restaurante


restaurante_praca = Restaurante("praça", "Gourmet")

restaurante_praca.receber_avaliacao("Gui", 3)
restaurante_praca.receber_avaliacao("Laís", 4)
restaurante_praca.receber_avaliacao("Laís", 1)
restaurante_praca.receber_avaliacao("Emy2", 2)
restaurante_praca.receber_avaliacao("Emy", 5)
restaurante_praca.receber_avaliacao("Emy", 6)

def main():
    Restaurante.listar_restaurantes()



if __name__ == "__main__":
    main()