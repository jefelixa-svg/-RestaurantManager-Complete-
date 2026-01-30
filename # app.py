# app.py
import os
import sys
from cli.menu_principal import MenuPrincipal
from database import db
import logging

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('restaurant.log'),
        logging.StreamHandler()
    ]
)

def inicializar_sistema():
    """Inicializa el sistema y crea tablas si no existen"""
    print("Inicializando sistema de gestión de restaurante...")
    
    try:
        # Conectar a la base de datos
        db.connect()
        
        # Crear tablas si no existen
        db.create_tables()
        
        print("✓ Sistema inicializado correctamente")
        print("✓ Base de datos configurada")
        
        return True
    except Exception as e:
        print(f"✗ Error inicializando sistema: {e}")
        logging.error(f"Error de inicialización: {e}")
        return False

def main():
    """Función principal"""
    print("\n" + "="*60)
    print("    SISTEMA DE GESTIÓN DE RESTAURANTE - v1.0")
    print("="*60)
    print("Multiempresa • Gestión Documental • Notas de Venta PDF")
    print("Desarrollado para cumplir con normativa SRI Ecuador")
    print("="*60)
    
    # Inicializar sistema
    if not inicializar_sistema():
        print("\nNo se pudo inicializar el sistema. Verifique:")
        print("1. PostgreSQL está instalado y corriendo")
        print("2. Las credenciales en .env son correctas")
        print("3. Tiene permisos para crear bases de datos")
        input("\nPresione Enter para salir...")
        sys.exit(1)
    
    # ID de empresa demo
    id_empresa = 1
    
    # Mostrar menú principal
    try:
        menu = MenuPrincipal(id_empresa)
        menu.mostrar_menu()
    except KeyboardInterrupt:
        print("\n\nSistema interrumpido por el usuario")
    except Exception as e:
        print(f"\nError en la aplicación: {e}")
        logging.error(f"Error en main: {e}")
    finally:
        # Cerrar conexión a la base de datos
        db.close()
        print("\n¡Hasta pronto!")

if __name__ == "__main__":
    main()
