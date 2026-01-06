# Sensei – Kanji Practice Tool

Sensei es una aplicación de escritorio para **practicar y memorizar kanjis por repetición**, sin muros de pago, sin gamificación forzada y sin promesas falsas.

No pretende enseñarte japonés.
No pretende reemplazar a un profesor.
Es **material de apoyo** para reforzar memoria y familiaridad con kanjis.

---

## Filosofía

- Práctica por **tandas pequeñas** (clusters)
- Repetición libre, sin castigos ni progreso obligatorio
- El usuario decide cuánto y cuándo practicar
- Información mínima y controlada:
  - Máx. 2 lecturas On
  - Máx. 2 lecturas Kun
- Nada de spam visual ni sobrecarga de datos

---

## Características

- Agrupación de kanjis por nivel JLPT
- Lecciones en clusters (por defecto 7 kanjis)
- Lección especial de **números**, ordenada y separada
- Navegación circular dentro de cada lección
- Soporte para Kanjidic2 XML
- UI en PySide6

---

## Lo que NO es

- No es Anki
- No es WaniKani
- No tiene sistema de progreso forzado
- No tiene muros de pago
- No usa timers, streaks ni penalizaciones

---

## Tecnologías

- Python 3
- PySide6 (Qt)
- Kanjidic2 XML

---

## Instalación (dev)

```bash
git clone https://github.com/Nedth9/sensei-kanji-practice.git
cd sensei-kanji-practice
pip install -r requirements.txt
python main.py


## Project status

This project is stable and usable.
Development is currently paused.
Contributions are welcome.
