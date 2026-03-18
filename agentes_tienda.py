from crewai import Agent, Task, Crew, Process, LLM
from crewai.project import CrewBase, agent, crew, task
import os
from dotenv import load_dotenv

# Cargamos las variables de entorno
load_dotenv()
api_key_groq = os.getenv("API_KEY_GROQ")

# Conectamos al modelo
llm = LLM(
    model="llama-3.3-70b-versatile",
    temperature=0.4, # Un poco más bajo para que el código sea más determinista y menos creativo
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key_groq
)

@CrewBase
class TiendaVideojuegosCrew():
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # --- AGENTES ---
    @agent
    def arquitecto_software(self) -> Agent: 
        return Agent(
            config=self.agents_config['arquitecto_software'],
            allow_delegation=False,
            verbose=True,
            llm=llm
        )
    
    @agent
    def desarrollador_frontend(self) -> Agent: 
        return Agent(
            config=self.agents_config['desarrollador_frontend'],
            allow_delegation=False,
            verbose=True,
            llm=llm
        )

    @agent
    def desarrollador_javascript(self) -> Agent: 
        return Agent(
            config=self.agents_config['desarrollador_javascript'],
            allow_delegation=False,
            verbose=True,
            llm=llm
        )

    @agent
    def auditor_calidad(self) -> Agent: 
        return Agent(
            config=self.agents_config['auditor_calidad'],
            allow_delegation=False,
            verbose=True,
            llm=llm
        )

    # --- TAREAS ---
    @task
    def definir_arquitectura(self) -> Task: 
        return Task(config=self.tasks_config['definir_arquitectura'])
    
    @task
    def crear_interfaz(self) -> Task: 
        return Task(config=self.tasks_config['crear_interfaz'])

    @task
    def programar_logica(self) -> Task: 
        return Task(config=self.tasks_config['programar_logica'])

    @task
    def auditar_proyecto(self) -> Task: 
        return Task(config=self.tasks_config['auditar_proyecto'])
    
    # --- CREW ---
    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[
                self.arquitecto_software(), 
                self.desarrollador_frontend(),
                self.desarrollador_javascript(),
                self.auditor_calidad()
            ],
            tasks=[
                self.definir_arquitectura(), 
                self.crear_interfaz(),
                self.programar_logica(),
                self.auditar_proyecto()
            ],
            process=Process.sequential, # Ejecución secuencial para que el frontend espere a la arquitectura, etc.
            verbose=True
        )