import tkinter as tk
from tkinter import ttk, messagebox
import math
import itertools
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

# -------------------------------
# Tourist Spot Dataset
# -------------------------------

spots = [
    {
        "name": "Pashupatinath Temple",
        "lat": 27.7104,
        "lon": 85.3488,
        "fee": 100,
        "tags": ["culture", "religious"]
    },
    {
        "name": "Swayambhunath Stupa",
        "lat": 27.7149,
        "lon": 85.2906,
        "fee": 200,
        "tags": ["culture", "heritage"]
    },
    {
        "name": "Garden of Dreams",
        "lat": 27.7125,
        "lon": 85.3170,
        "fee": 150,
        "tags": ["nature", "relaxation"]
    },
    {
        "name": "Chandragiri Hills",
        "lat": 27.6616,
        "lon": 85.2458,
        "fee": 700,
        "tags": ["nature", "adventure"]
    },
    {
        "name": "Kathmandu Durbar Square",
        "lat": 27.7048,
        "lon": 85.3076,
        "fee": 100,
        "tags": ["culture", "heritage"]
    }
]

# -------------------------------
# Distance Calculation
# -------------------------------

def distance(a, b):
    return math.sqrt((a["lat"] - b["lat"]) ** 2 + (a["lon"] - b["lon"]) ** 2)

# -------------------------------
# Heuristic Greedy Algorithm
# -------------------------------

def heuristic_plan(time_limit, budget, interests):
    visited = []
    remaining = spots.copy()
    total_cost = 0
    total_time = 0
    current = None

    while remaining:
        best = None
        best_score = -1

        for s in remaining:
            if total_cost + s["fee"] > budget:
                continue

            interest_score = len(set(interests).intersection(s["tags"]))
            dist = distance(current, s) if current else 0
            travel_time = dist * 10

            if total_time + travel_time + 1 > time_limit:
                continue

            score = interest_score * 5 - dist

            if score > best_score:
                best_score = score
                best = s

        if best is None:
            break

        visited.append(best)
        remaining.remove(best)

        if current:
            total_time += distance(current, best) * 10

        total_time += 1
        total_cost += best["fee"]
        current = best

    return visited, total_cost, total_time

# -------------------------------
# Brute Force (small dataset)
# -------------------------------

def brute_force(time_limit, budget, interests):
    best_plan = []
    best_score = 0
    
    for r in range(1, 6):
        for perm in itertools.permutations(spots, r):
            cost = sum(s["fee"] for s in perm)

            if cost > budget:
                continue

            score = sum(len(set(interests).intersection(s["tags"])) for s in perm)

            if score > best_score:
                best_score = score
                best_plan = list(perm)

    # Calculate time for display purposes
    total_time = 0
    total_cost = 0
    current = None
    for s in best_plan:
        if current:
            total_time += distance(current, s) * 10
        total_time += 1
        total_cost += s["fee"]
        current = s

    return best_plan, total_cost, total_time

# -------------------------------
# Visualization (Embedded)
# -------------------------------

class MapFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.figure = plt.Figure(figsize=(5, 4), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        
        # Add toolbar
        self.toolbar = NavigationToolbar2Tk(self.canvas, self)
        self.toolbar.update()

    def update_map(self, route):
        self.ax.clear()
        if not route:
            self.ax.text(0.5, 0.5, "No route generated", ha='center', va='center')
            self.canvas.draw()
            return

        x = [s["lon"] for s in route]
        y = [s["lat"] for s in route]

        self.ax.plot(x, y, marker="o", color="blue", linestyle="-", linewidth=2, markersize=8)
        
        for i, s in enumerate(route):
            self.ax.text(x[i], y[i], s["name"], fontsize=8, ha='center', va='bottom')
            self.ax.text(x[i], y[i]+0.002, str(i+1), fontsize=10, color='red', ha='center', fontweight='bold')

        self.ax.set_title("Suggested Tourist Route", fontsize=12)
        self.ax.set_xlabel("Longitude")
        self.ax.set_ylabel("Latitude")
        self.ax.grid(True, linestyle='--', alpha=0.6)
        
        self.ax.set_xlim(min(x)-0.01, max(x)+0.01)
        self.ax.set_ylim(min(y)-0.01, max(y)+0.01)

        self.canvas.draw()

# -------------------------------
# GUI Logic
# -------------------------------

class TouristPlannerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Kathmandu Tourist Itinerary Planner")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)

        # Apply Theme
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TButton", padding=6, font=('Arial', 10))
        style.configure("TLabel", font=('Arial', 10))
        style.configure("Header.TLabel", font=('Arial', 14, 'bold'))
        style.configure("TFrame", background="#f0f0f0")

        # --- Main Container ---
        main_frame = ttk.Frame(root, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Top Frame (Inputs) ---
        input_frame = ttk.LabelFrame(main_frame, text="Trip Configuration", padding=15)
        input_frame.pack(fill=tk.X, padx=5, pady=5)

        # Row 1: Time & Budget
        ttk.Label(input_frame, text="Available Time (hours):").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.time_entry = ttk.Entry(input_frame, width=15)
        self.time_entry.insert(0, "8")
        self.time_entry.grid(row=0, column=1, sticky=tk.W, padx=5)

        ttk.Label(input_frame, text="Max Budget (NPR):").grid(row=0, column=2, sticky=tk.W, pady=5)
        self.budget_entry = ttk.Entry(input_frame, width=15)
        self.budget_entry.insert(0, "1500")
        self.budget_entry.grid(row=0, column=3, sticky=tk.W, padx=5)

        # Row 2: Interests
        ttk.Label(input_frame, text="Interests:").grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.nature_var = tk.BooleanVar()
        self.culture_var = tk.BooleanVar()
        self.adventure_var = tk.BooleanVar()

        ttk.Checkbutton(input_frame, text="Nature", variable=self.nature_var).grid(row=1, column=1, sticky=tk.W, padx=5)
        ttk.Checkbutton(input_frame, text="Culture", variable=self.culture_var).grid(row=1, column=2, sticky=tk.W, padx=5)
        ttk.Checkbutton(input_frame, text="Adventure", variable=self.adventure_var).grid(row=1, column=3, sticky=tk.W, padx=5)

        # Row 3: Algorithm Selection
        ttk.Label(input_frame, text="Algorithm:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.algorithm_var = tk.StringVar(value="Greedy")
        algorithm_combo = ttk.Combobox(input_frame, textvariable=self.algorithm_var, values=["Greedy (Fast)", "Brute Force (Optimal)"], state="readonly", width=20)
        algorithm_combo.grid(row=2, column=1, sticky=tk.W, padx=5)

        # --- Middle Frame (Results & Map) ---
        middle_frame = ttk.Frame(main_frame)
        middle_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Results Panel
        results_frame = ttk.LabelFrame(middle_frame, text="Itinerary Results", padding=10)
        results_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        self.output = tk.Listbox(results_frame, width=50, height=10, font=('Arial', 9))
        self.output.pack(fill=tk.BOTH, expand=True, pady=5)

        self.stats_label = ttk.Label(results_frame, text="Cost: - | Time: -", font=('Arial', 10, 'bold'))
        self.stats_label.pack(fill=tk.X, pady=5)

        # Map Panel
        self.map_frame = MapFrame(middle_frame)
        self.map_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))

        # --- Bottom Frame (Status & Actions) ---
        bottom_frame = ttk.Frame(main_frame)
        bottom_frame.pack(fill=tk.X, padx=5, pady=5)

        self.status_label = ttk.Label(bottom_frame, text="Ready to generate itinerary", foreground="green")
        self.status_label.pack(side=tk.LEFT, padx=5)

        ttk.Button(bottom_frame, text="Generate Itinerary", command=self.generate, width=20).pack(side=tk.RIGHT, padx=5)
        ttk.Button(bottom_frame, text="Reset", command=self.reset, width=10).pack(side=tk.RIGHT, padx=5)

    def get_interests(self):
        interests = []
        if self.nature_var.get():
            interests.append("nature")
        if self.culture_var.get():
            interests.append("culture")
        if self.adventure_var.get():
            interests.append("adventure")
        return interests

    def generate(self):
        try:
            time_limit = float(self.time_entry.get())
            budget = int(self.budget_entry.get())
            interests = self.get_interests()

            if not interests:
                self.status_label.config(text="Error: Please select at least one interest", foreground="red")
                return

            if time_limit <= 0 or budget <= 0:
                self.status_label.config(text="Error: Time and budget must be positive", foreground="red")
                return

            self.status_label.config(text="Generating itinerary...", foreground="blue")
            self.root.update()

            algorithm = self.algorithm_var.get()
            
            if algorithm == "Greedy (Fast)":
                route, cost, time = heuristic_plan(time_limit, budget, interests)
                self.status_label.config(text=f"Generated in {len(route)} spots", foreground="green")
            else:
                route, cost, time = brute_force(time_limit, budget, interests)
                self.status_label.config(text=f"Generated in {len(route)} spots (Note: Time limit not enforced)", foreground="green")

            # Update Results
            self.output.delete(0, tk.END)
            if not route:
                self.output.insert(tk.END, "No valid itinerary found with current constraints.")
                self.stats_label.config(text="Cost: - | Time: -")
            else:
                for i, s in enumerate(route):
                    self.output.insert(tk.END, f"{i+1}. {s['name']}")
                self.output.insert(tk.END, f"\nTotal Cost: {cost} NPR")
                self.output.insert(tk.END, f"Total Time: {round(time, 2)} hours")
                self.stats_label.config(text=f"Cost: {cost} NPR | Time: {round(time, 2)} hrs")

            # Update Map
            self.map_frame.update_map(route)

        except ValueError:
            self.status_label.config(text="Error: Please enter valid numbers", foreground="red")
        except Exception as e:
            self.status_label.config(text=f"Error: {str(e)}", foreground="red")

    def reset(self):
        self.time_entry.delete(0, tk.END)
        self.time_entry.insert(0, "8")
        self.budget_entry.delete(0, tk.END)
        self.budget_entry.insert(0, "1500")
        self.nature_var.set(False)
        self.culture_var.set(False)
        self.adventure_var.set(False)
        self.algorithm_var.set("Greedy")
        self.output.delete(0, tk.END)
        self.stats_label.config(text="Cost: - | Time: -")
        self.map_frame.update_map([])
        self.status_label.config(text="Ready to generate itinerary", foreground="green")

# -------------------------------
# Main Application
# -------------------------------

if __name__ == "__main__":
    root = tk.Tk()
    app = TouristPlannerApp(root)
    root.mainloop()