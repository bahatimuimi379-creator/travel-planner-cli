from services.travel_service import TravelService
from cli.main_menu import main_menu


def run():
    service = TravelService()
    main_menu(service)


if __name__ == "__main__":
    run()