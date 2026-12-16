from services.travel_service import TravelService
from services.seed import add_starter_data
from cli.main_menu import main_menu


def run():
    service = TravelService()
    add_starter_data(service)
    try:
        main_menu(service)
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")


if __name__ == "__main__":
    run()