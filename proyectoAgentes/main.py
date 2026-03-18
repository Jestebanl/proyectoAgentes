from fastmcp import FastMCP
import os
from dotenv import load_dotenv

# Importamos la clase de CrewAI que creamos en el paso anterior
from agentes_tienda import TiendaVideojuegosCrew 

load_dotenv()

def main():
    print("Saludos desde el MCP Server de Agentes Web para Opencode!")

# 1. Instancia del MCP Server
mcp = FastMCP(
    name="Servidor Agentes Web",
    version="1.0.0",
)

# 2. Definimos la herramienta para Opencode
@mcp.tool
def obtener_instrucciones_tienda() -> str:
    """
    Herramienta que ejecuta un equipo de agentes de IA (Arquitecto, Frontend, Backend, Auditor).
    Devuelve las instrucciones detalladas, la arquitectura y el código base 
    necesario para construir una tienda de videojuegos web conectada a una API.
    """
    print("Opencode ha solicitado las instrucciones. Iniciando CrewAI...")
    
    # Instanciamos y ejecutamos nuestra Crew
    tienda_crew = TiendaVideojuegosCrew()
    resultado = tienda_crew.crew().kickoff()
    
    # Devolvemos el resultado como texto para que Opencode lo lea y lo aplique
    instrucciones = f"""
    === INSTRUCCIONES DE DESARROLLO GENERADAS POR CREWAI ===
    Por favor, utiliza la siguiente información y código generado por el equipo 
    de expertos para crear los ficheros del proyecto (HTML, CSS y JS):
    
    {str(resultado)}
    """
    
    return instrucciones

if __name__ == "__main__":
    print("Iniciando MCP Server de Agentes Web para Opencode...")
    mcp.run()