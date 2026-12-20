🦠 MicroDex

Una guía digital de microorganismos y agentes infecciosos para las ciencias de la salud.

MicroDex es un proyecto orientado a desarrollar una guía digital que facilite la consulta, exploración y comprensión de microorganismos y agentes infecciosos de importancia médica.

Inspirado en la experiencia de exploración de una Pokédex, MicroDex busca transformar información microbiológica compleja en fichas científicas estructuradas, visuales y fáciles de consultar.

Su propósito es reunir información relevante para el aprendizaje y la práctica médica, manteniendo una organización intuitiva y respaldando el contenido mediante fuentes científicas verificables.

«Estado del proyecto: En desarrollo — fase de construcción del MVP.»

---

🎯 Visión del proyecto

La información sobre microorganismos se encuentra distribuida entre libros, artículos científicos, bases de datos y diferentes recursos especializados.

Aunque estos recursos contienen información valiosa, localizar, organizar y relacionar los datos necesarios puede resultar poco práctico durante el estudio o la consulta.

MicroDex pretende ofrecer un espacio centralizado donde estudiantes y profesionales de las ciencias de la salud puedan explorar microorganismos mediante fichas organizadas, con información microbiológica, clínica y diagnóstica.

Objetivos principales

- Organizar información microbiológica en fichas estructuradas.
- Facilitar la búsqueda y consulta de microorganismos.
- Presentar información científica de manera clara e intuitiva.
- Incorporar referencias bibliográficas y fuentes verificables.
- Facilitar el aprendizaje y la consulta de información de interés médico.

👥 Usuarios objetivo

MicroDex está pensado principalmente para:

- Estudiantes de Medicina y otras ciencias de la salud.
- Profesionales sanitarios.
- Personas interesadas en microbiología médica.

🔬 Características previstas

El proyecto se desarrollará progresivamente. Las funcionalidades previstas incluyen:

- Catálogo de microorganismos: exploración de los registros disponibles.
- Búsqueda: localización por nombre científico y sinónimos.
- Filtros: clasificación por grupos microbiológicos y características.
- Fichas individuales: presentación estructurada de información científica.
- Información clínica: microorganismos asociados a enfermedades y manifestaciones clínicas.
- Diagnóstico: métodos y características relevantes para la identificación.
- Resistencia antimicrobiana: información contextualizada y respaldada por fuentes.
- Referencias bibliográficas: trazabilidad de la información presentada.

🧬 Organización de las fichas

Cada microorganismo tendrá una ficha organizada en diferentes secciones, según la información disponible y aplicable.

Entre ellas:

Sección| Contenido
Identificación| Nombre científico, sinónimos y clasificación.
Microbiología| Morfología, características y fisiología.
Patogenicidad| Factores de virulencia y mecanismos de patogénesis.
Clínica| Enfermedades asociadas y manifestaciones clínicas.
Diagnóstico| Métodos de identificación y consideraciones diagnósticas.
Resistencia| Mecanismos y perfiles de resistencia antimicrobiana.
Referencias| Fuentes bibliográficas y recursos científicos.

No todos los microorganismos tendrán necesariamente los mismos campos. La estructura deberá permitir representar sus particularidades biológicas y clínicas.

🛠️ Tecnologías

MicroDex utilizará inicialmente las siguientes tecnologías:

Tecnología| Propósito
Python| Lenguaje principal.
Flask| Framework backend.
SQLite| Sistema de gestión de base de datos.
SQLAlchemy 2.x| ORM y acceso a datos.
HTML5| Estructura de las páginas.
CSS3| Diseño y presentación.
JavaScript| Interactividad del frontend.
Jinja2| Motor de plantillas integrado con Flask.
pytest| Pruebas automatizadas.
Ruff| Análisis y calidad del código.
Git| Control de versiones.

Arquitectura

El proyecto utilizará una arquitectura monolítica organizada mediante Blueprints de Flask.

La organización será funcional: cada Blueprint agrupará las rutas y recursos correspondientes a una funcionalidad de MicroDex.

Los componentes compartidos, como modelos, servicios y acceso a datos, estarán separados para evitar dependencias innecesarias.

Se utilizará el patrón Application Factory para la creación y configuración de la aplicación.

📁 Estructura del proyecto

microdex/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   │
│   ├── blueprints/
│   │   ├── main/
│   │   ├── catalog/
│   │   └── admin/
│   │
│   ├── models/
│   ├── services/
│   ├── database/
│   ├── templates/
│   └── static/
│
├── tests/
├── instance/
├── migrations/
│
├── .gitignore
├── .env.example
├── pyproject.toml
├── requirements.txt
├── README.md
└── run.py

La estructura se irá completando conforme se implementen las funcionalidades del proyecto.

⚙️ Instalación y ejecución

1. Clonar el repositorio

git clone <URL_DEL_REPOSITORIO>
cd microdex

2. Crear un entorno virtual

python -m venv .venv

Activarlo:

Linux / macOS:

source .venv/bin/activate

Windows:

.venv\Scripts\activate

3. Instalar dependencias

pip install -r requirements.txt

4. Ejecutar la aplicación

Una vez implementado el punto de entrada:

python run.py

La dirección local de desarrollo será:

http://127.0.0.1:5000

«Estas instrucciones describen el procedimiento previsto. La ejecución completa dependerá de que la aplicación y sus componentes estén implementados.»

🧪 Pruebas

El proyecto utilizará "pytest" para verificar el funcionamiento de sus componentes.

Para ejecutar las pruebas:

pytest

📚 Fuentes de información

MicroDex pretende construir su base de conocimientos a partir de fuentes científicas y recursos especializados.

Entre las fuentes que se consideran relevantes se encuentran:

- "NCBI" (https://www.ncbi.nlm.nih.gov/)
- "LPSN" (https://lpsn.dsmz.de/)
- "BacDive" (https://bacdive.dsmz.de/)
- "ICTV" (https://ictv.global/)
- "CDC DPDx" (https://www.cdc.gov/dpdx/)

La incorporación de información externa deberá respetar las licencias, condiciones de uso y requisitos de atribución de cada fuente.

⚕️ Consideraciones científicas y de uso

MicroDex es un proyecto educativo y de consulta científica.

La información presentada no pretende sustituir el juicio clínico, la evaluación individual del paciente ni las guías y protocolos médicos vigentes.

Los datos sobre diagnóstico y resistencia antimicrobiana deberán interpretarse considerando el contexto clínico, epidemiológico y microbiológico correspondiente.

La información científica deberá contar con referencias verificables y procesos de revisión antes de su publicación.

🗺️ Hoja de ruta

El desarrollo se plantea por etapas:

- [ ] Definición de la estructura base del proyecto.
- [ ] Configuración de Flask y Blueprints.
- [ ] Configuración de SQLAlchemy y SQLite.
- [ ] Diseño del modelo de datos.
- [ ] Implementación del catálogo.
- [ ] Implementación de las fichas individuales.
- [ ] Búsqueda y filtros.
- [ ] Integración de referencias bibliográficas.
- [ ] Pruebas automatizadas.
- [ ] Revisión y mejora de la interfaz.
- [ ] Preparación de una primera versión funcional del MVP.

🤝 Contribuciones

MicroDex es un proyecto en desarrollo. Las sugerencias, observaciones y contribuciones orientadas a mejorar su organización, utilidad y rigor científico serán bienvenidas.

📄 Licencia

La licencia del proyecto está pendiente de definir.

---

MicroDex — Explorar, comprender y consultar el mundo de los microorganismos.