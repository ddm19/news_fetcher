# prueba_onepiece_gg.py

import logging
from scrapers.pokemonzone import get_latest_news

def main():
    # Configura logging en modo DEBUG para ver posibles errores internos
    logging.basicConfig(level=logging.DEBUG, format="%(asctime)s %(levelname)s %(message)s")

    print("🔍 Testing PokemonZone scraper...")
    try:
        noticia = get_latest_news()
        if noticia:
            print("\n✅ News obtained:")
            print(f"  Title: {noticia['title']}")
            print(f"  Date:  {noticia['date']}")
            print(f"  URL:   {noticia['url']}")
        else:
            print("\n❌ No se encontró ninguna noticia o hubo un error de parsing.")
    except Exception as e:
        # Si algo explota en el scraper, aquí lo cazamos
        logging.exception("💥 Excepción al ejecutar el scraper:")
        print("❌ Ha ocurrido un error al ejecutar el scraper. Revisa el log.")

if __name__ == "__main__":
    main()
