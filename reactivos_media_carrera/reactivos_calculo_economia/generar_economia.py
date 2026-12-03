"""Genera la selección para Economía usando el banco MATD124 existente."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
source = (ROOT.parent / 'reactivos_calculo/propuesta_reactivos_MATD124.tex').read_text(encoding='utf-8')
selected = [(5, 'Básico', 'Continuidad', 'B'), (8, 'Medio', 'Derivación implícita', 'C'),
            (9, 'Medio', 'Extremos y signo de la derivada', 'B'),
            (6, 'Alto', 'Existencia y unicidad de un cero', 'D')]
questions = dict((int(n), body.strip()) for n, body in re.findall(
    r'\\reactivo\{(\d+)\}(.*?)(?=\\reactivo\{|\\ifsoluciones)', source, re.S))
explanations = re.split(r'\\item\s+', source.split(r'\section*{Justificaciones}')[1].split(r'\end{enumerate}')[0])[1:]
preamble = source.split(r'\begin{document}')[0]
preamble = preamble.replace(r'\solucionestrue', r'\ifdefined\versionestudiante\solucionesfalse\else\solucionestrue\fi')
header = r'''\begin{document}
\begin{center}
{\Large\bfseries Reactivos de Cálculo Diferencial}\\[4pt]
{\large Economía --- Autoevaluación de media carrera 2026-B}\\[4pt]
Evelyn Gabriela Cueva Jaramillo\\
3 de diciembre de 2026
\end{center}
\section*{Instrucciones}
Seleccione una sola respuesta por pregunta. Cada pregunta tiene cuatro alternativas
y únicamente una es correcta. Las funciones y variables son reales.
Tiempo orientativo total: 12 minutos. No se permite el uso de formularios.
'''
body = ''
for i, (old, level, topic, key) in enumerate(selected, 1):
    body += '\\reactivo{' + str(i) + '}' + questions[old] + '\n\n'
    if i == 2:
        body += '\\clearpage\n'
review = r'\ifsoluciones\clearpage\section*{Clave y ficha docente}' + '\n'
review += 'Dificultades y tiempos estimados por criterio docente; no calibrados empíricamente.\n\n'
review += r'\begin{tabular}{cclc}\hline Reactivo & Clave & Dificultad & Origen MATD124\\\hline' + '\n'
for i, (old, level, topic, key) in enumerate(selected, 1):
    review += f'{i} & {key} & {level} & {old}\\\\\n'
review += r'\hline\end{tabular}\section*{Justificaciones}\begin{enumerate}' + '\n'
for old, level, topic, key in selected:
    review += '\\item ' + explanations[old-1].strip() + '\n\n'
review += r'\end{enumerate}\fi\end{document}' + '\n'
(ROOT / 'ReactivosCalculoEconomia2026B.tex').write_text(preamble + header + body + review, encoding='utf-8')
(ROOT / 'ReactivosCalculoEconomia2026B_estudiantes.tex').write_text(
    '\\def\\versionestudiante{1}\n\\input{ReactivosCalculoEconomia2026B.tex}\n', encoding='utf-8')

quiz = ET.Element('quiz')
def moodle_math(text):
    return re.sub(r'\$(.*?)\$', lambda m: r'\(' + m.group(1) + r'\)', text, flags=re.S)
category = ET.SubElement(quiz, 'question', type='category')
ET.SubElement(ET.SubElement(category, 'category'), 'text').text = '$course$/Economia-2026B/Calculo-Diferencial'
for i, (old, level, topic, key) in enumerate(selected, 1):
    statement, alternatives = questions[old].split(r'\begin{alternativas}')
    statement = statement.strip()[1:-1]
    options = re.split(r'\\item\s+', alternatives.split(r'\end{alternativas}')[0])[1:]
    assert len(options) == 4
    q = ET.SubElement(quiz, 'question', type='multichoice')
    ET.SubElement(ET.SubElement(q, 'name'), 'text').text = f'economia-2026B-calculo-{i:02d}'
    ET.SubElement(ET.SubElement(q, 'questiontext', format='plain_text'), 'text').text = moodle_math(statement)
    ET.SubElement(q, 'defaultgrade').text = '1'
    ET.SubElement(q, 'penalty').text = '0'
    ET.SubElement(q, 'single').text = 'true'
    ET.SubElement(q, 'shuffleanswers').text = 'false'
    ET.SubElement(q, 'answernumbering').text = 'ABCD'
    for letter, option in zip('ABCD', options):
        a = ET.SubElement(q, 'answer', fraction='100' if letter == key else '0', format='plain_text')
        ET.SubElement(a, 'text').text = moodle_math(option.strip())
ET.indent(quiz)
ET.ElementTree(quiz).write(ROOT / 'ReactivosCalculoEconomia2026B.xml', encoding='utf-8', xml_declaration=True)
model = (ROOT.parent / 'reactivos_calculo/ReactivosCalculoMoodle.tex').read_text(encoding='utf-8')
moodle_preamble = model.split(r'\begin{document}')[0]
moodle_preamble = moodle_preamble.replace(r'\usepackage{aleph-comandos}',
    '\\makeatletter\n\\def\\input@path{{../reactivos_calculo/}}\n\\makeatother\n\\usepackage{aleph-comandos}')
moodle_preamble = moodle_preamble.replace(r'\title{Reactivos Cálculo Diferencial}',
    r'\title{Reactivos de Cálculo Diferencial\\Economía 2026-B}')
moodle_preamble += '\\date{3 de diciembre de 2026}\n'
moodle_body = '\\begin{document}\n\\maketitle\n\\begin{quiz}{Economia-2026B-Calculo-Diferencial}\n'
for i, (old, level, topic, key) in enumerate(selected, 1):
    statement, alternatives = questions[old].split(r'\begin{alternativas}')
    options = re.split(r'\\item\s+', alternatives.split(r'\end{alternativas}')[0])[1:]
    if i == 3:
        moodle_body += '\\clearpage\n'
    moodle_body += '\\begin{multi}[single=true,shuffle=false,penalty=0]{economia-2026B-calculo-' + f'{i:02d}' + '}\n'
    moodle_body += statement.strip()[1:-1] + '\n'
    for letter, option in zip('ABCD', options):
        moodle_body += ('\\item* ' if letter == key else '\\item[fraction=0] ') + option.strip() + '\n'
    moodle_body += '\\end{multi}\n\n'
moodle_body += '\\end{quiz}\n\\end{document}\n'
(ROOT / 'ReactivosCalculoEconomiaMoodle.tex').write_text(moodle_preamble + moodle_body, encoding='utf-8')
print('Generados: fuente docente, fuente estudiantil y Moodle XML (4 preguntas).')
