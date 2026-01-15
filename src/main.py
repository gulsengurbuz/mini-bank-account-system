from  src.application.bank_service import bankService
from src.presentation.cli import CLI

def main():
    service = bankService()
    cli = CLI(service)
    cli.run()
    print ("program başladı")

if __name__ == "__main__":
    main()



