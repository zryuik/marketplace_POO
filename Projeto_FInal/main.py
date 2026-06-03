from gerenciador import GerenciadorMarketplace
from menu import MenuInterativo


def main():
    gerenciador = GerenciadorMarketplace()
    menu = MenuInterativo(gerenciador)
    menu.exibir_menu_principal()


if __name__ == '__main__':
    main()
