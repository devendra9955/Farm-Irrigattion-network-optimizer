import tkinter as tk
from tkinter import messagebox
import networkx as nx
import matplotlib.pyplot as plt


edges = []

def add_edge():
    try:
        n1 = entry_node1.get().strip()
        n2 = entry_node2.get().strip()
        w = float(entry_weight.get())
        
        if n1 == "" or n2 == "":
            messagebox.showerror("Error", "Enter both plot names!")
            return
        
        edges.append((n1, n2, w))
        messagebox.showinfo("Added", f"Edge added: {n1} — {n2} (Cost {w})")
        entry_node1.delete(0, tk.END)
        entry_node2.delete(0, tk.END)
        entry_weight.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid weight (number).")


def visualize_network():
    if not edges:
        messagebox.showerror("Error", "Add some edges first!")
        return

    G = nx.Graph()
    G.add_weighted_edges_from(edges)

    pos = nx.spring_layout(G)
    plt.figure(figsize=(6, 4))
    nx.draw(G, pos, with_labels=True, node_color='lightgreen', node_size=700)
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
    plt.title("Original Farm Irrigation Network")
    plt.show()

def optimize_network():
    if not edges:
        messagebox.showerror("Error", "Add some edges first!")
        return

    G = nx.Graph()
    G.add_weighted_edges_from(edges)

    mst = nx.minimum_spanning_tree(G)
    total_cost = sum(nx.get_edge_attributes(mst, 'weight').values())

    pos = nx.spring_layout(G)
    plt.figure(figsize=(6, 4))
    nx.draw(mst, pos, with_labels=True, node_color='lightblue', node_size=700)
    labels = nx.get_edge_attributes(mst, 'weight')
    nx.draw_networkx_edge_labels(mst, pos, edge_labels=labels)
    plt.title("Optimized Irrigation Network (MST)")
    plt.show()

    messagebox.showinfo("Optimization Complete", f"Total Pipeline Cost: {total_cost}")


root = tk.Tk()
root.title("Farm Irrigation Network Optimizer")
root.geometry("400x400")
root.config(bg="#e8f5e9")


tk.Label(root, text="🌿 Farm Irrigation Network Optimizer", font=("Arial", 14, "bold"), bg="#e8f5e9", fg="#2e7d32").pack(pady=10)


frame = tk.Frame(root, bg="#e8f5e9")
frame.pack(pady=10)

tk.Label(frame, text="Plot 1:", bg="#e8f5e9").grid(row=0, column=0, padx=5, pady=5)
entry_node1 = tk.Entry(frame, width=10)
entry_node1.grid(row=0, column=1)

tk.Label(frame, text="Plot 2:", bg="#e8f5e9").grid(row=1, column=0, padx=5, pady=5)
entry_node2 = tk.Entry(frame, width=10)
entry_node2.grid(row=1, column=1)

tk.Label(frame, text="Pipe Length (Cost):", bg="#e8f5e9").grid(row=2, column=0, padx=5, pady=5)
entry_weight = tk.Entry(frame, width=10)
entry_weight.grid(row=2, column=1)


tk.Button(root, text="➕ Add Connection", command=add_edge, bg="#a5d6a7", fg="black", width=20).pack(pady=5)
tk.Button(root, text="🌾 Visualize Network", command=visualize_network, bg="#81c784", fg="black", width=20).pack(pady=5)
tk.Button(root, text="💧 Optimize Irrigation", command=optimize_network, bg="#4caf50", fg="white", width=20).pack(pady=5)
tk.Button(root, text="Exit", command=root.destroy, bg="#c8e6c9", fg="black", width=10).pack(pady=10)

root.mainloop()