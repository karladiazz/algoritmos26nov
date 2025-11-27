import streamlit as st
import time
from maze_solver import MAZE, START, END   # Archivo que ya tienes
from collections import deque

st.set_page_config(page_title="Laberinto BFS - Karla Patricia Díaz Anaya")

st.title("🔵 Algoritmo BFS en Laberinto – Karla Patricia Díaz Anaya")

# ----------------------------
# BFS QUE REGRESA path + visitados + tiempo
# ----------------------------
def bfs_with_data(maze, start, goal):
    n = len(maze)
    m = len(maze[0])

    visited = [[False] * m for _ in range(n)]
    parent = [[None] * m for _ in range(n)]
    queue = deque()

    # Movimientos
    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    # Para mostrar los nodos visitados
    visitados_list = []

    # Tiempo
    start_time = time.time()

    queue.append(start)
    visited[start[0]][start[1]] = True
    visitados_list.append(start)

    while queue:
        x, y = queue.popleft()

        if (x, y) == goal:
            end_time = time.time()
            return parent, visitados_list, end_time - start_time

        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]

            if 0 <= nx < n and 0 <= ny < m:
                if maze[nx][ny] == 0 and not visited[nx][ny]:
                    visited[nx][ny] = True
                    parent[nx][ny] = (x, y)
                    queue.append((nx, ny))
                    visitados_list.append((nx, ny))

    end_time = time.time()
    return None, visitados_list, end_time - start_time


# ----------------------------
# Reconstruye el camino
# ----------------------------
def build_path(parent, start, goal):
    path = []
    x, y = goal

    while (x, y) != start:
        path.append((x, y))
        x, y = parent[x][y]

    path.append(start)
    path.reverse()
    return path


# ----------------------------
# Render del laberinto
# ----------------------------
def render_maze(maze, path=None, title=""):
    if path is None:
        path = []

    st.subheader(title)

    display_maze = []
    for r_idx, row in enumerate(maze):
        line = ""
        for c_idx, val in enumerate(row):
            if (r_idx, c_idx) == START:
                line += "🚀"
            elif (r_idx, c_idx) == END:
                line += "🏁"
            elif (r_idx, c_idx) in path:
                line += "🔷"      # Camino final azul
            elif val == 1:
                line += "⬛"       # Muro
            else:
                line += "⬜"       # Libre
        display_maze.append(line)

    st.markdown("<br>".join(display_maze), unsafe_allow_html=True)


# ----------------------------
# INTERFAZ STREAMLIT
# ----------------------------

st.sidebar.header("Opciones")
solve_button = st.sidebar.button("🔍 Resolver con BFS")

render_maze(MAZE, title="Laberinto Original")

if solve_button:

    parent, visitados, tiempo = bfs_with_data(MAZE, START, END)

    st.success("✔ BFS ejecutado correctamente")

    # Mostrar nodos visitados
    st.subheader("📌 Nodos visitados (en orden):")
    st.code("\n".join(str(v) for v in visitados))

    # Construir camino
    path = build_path(parent, START, END)

    # Mostrar laberinto con solución
    render_maze(MAZE, path, title="Laberinto Resuelto con BFS")

    # Mostrar tiempo
    st.subheader("⏱ Tiempo de ejecución:")
    st.write(f"{tiempo:.5f} segundos")
