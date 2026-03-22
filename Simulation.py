import tkinter as tk
import random
import time
import threading

class FogVMSimulation:

    def __init__(self, vm_count=10, task_count=60):
        self.vm_count = vm_count
        self.task_count = task_count
        self.completed = 0

        self.root = tk.Tk()
        self.root.title("Fog → VM Load Balancing Simulation")
        self.root.geometry("1200x700")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(self.root, width=1200, height=700, bg="#020617")
        self.canvas.pack()

        self.fog_nodes = []
        self.lines = []
        self.vm_boxes = []

        self.draw_header()
        self.draw_fog_nodes()
        self.draw_aggregation_block()
        self.animate_lines()

        self.root.after(1000, self.data_collection_phase)
        self.root.mainloop()

    # ---------- UI ELEMENTS ----------

    def draw_header(self):
        self.counter_text = self.canvas.create_text(
            600, 30,
            text=f"Tasks Completed: 0 / {self.task_count}",
            fill="#22c55e",
            font=("Arial", 18, "bold")
        )

        self.status_text = self.canvas.create_text(
            600, 350,
            text="Initializing System...",
            fill="#38bdf8",
            font=("Arial", 26, "bold")
        )

    def draw_fog_nodes(self):
        y = 120
        for i in range(5):
            x = 150 + i * 200
            node = self.canvas.create_oval(
                x-45, y-45, x+45, y+45,
                fill="#38bdf8", outline="white", width=3
            )
            text = self.canvas.create_text(
                x, y, text=f"Fog {i+1}",
                fill="black", font=("Arial", 12, "bold")
            )
            self.fog_nodes.append((node, text))

    def draw_aggregation_block(self):
        self.agg_block = self.canvas.create_rectangle(
            450, 240, 750, 320,
            fill="#a855f7", outline="white", width=3
        )
        self.agg_text = self.canvas.create_text(
            600, 280,
            text="DATA AGGREGATION",
            fill="white", font=("Arial", 14, "bold")
        )

    def animate_lines(self):
        for node, _ in self.fog_nodes:
            x1, y1, x2, y2 = self.canvas.coords(node)
            cx = (x1 + x2) / 2
            cy = (y1 + y2) / 2
            line = self.canvas.create_line(
                cx, cy, 600, 280,
                fill="white", width=2, dash=(6, 3)
            )
            self.lines.append(line)

    # ---------- PHASE 1: DATA COLLECTION ----------

    def data_collection_phase(self):
        self.canvas.itemconfig(self.status_text,
                                text="Collecting data from Fog nodes...")
        threading.Thread(target=self.collect_data).start()

    def collect_data(self):
        for i in range(30):
            self.canvas.itemconfig(
                self.status_text,
                text=f"Collecting data... {30-i} seconds remaining"
            )
            time.sleep(1)

        self.root.after(0, self.start_vm_phase)

    # ---------- PHASE 2: VM CREATION ----------

    def start_vm_phase(self):
        self.canvas.itemconfig(self.status_text,
                                text="Deploying Virtual Machines...")
        self.fade_out_fog()
        self.create_vms()
        threading.Thread(target=self.run_tasks).start()

    def fade_out_fog(self):
        for node, text in self.fog_nodes:
            self.canvas.delete(node)
            self.canvas.delete(text)
        for line in self.lines:
            self.canvas.delete(line)
        self.canvas.delete(self.agg_block)
        self.canvas.delete(self.agg_text)

    def create_vms(self):
        base_width = 1000 / self.vm_count
        y = 520

        for i in range(self.vm_count):
            x = 100 + i * base_width
            box = self.canvas.create_rectangle(
                x, y, x+base_width-12, y+90,
                fill="#22c55e", outline="white", width=2
            )
            text = self.canvas.create_text(
                x + base_width/2 - 6,
                y+45,
                text=f"VM {i}",
                fill="black",
                font=("Arial", 10, "bold")
            )
            self.vm_boxes.append((box, text))

    # ---------- PHASE 3: TASK EXECUTION ----------

    def run_tasks(self):
        self.canvas.itemconfig(self.status_text,
                                text="Running Task Scheduling...")

        active_vms = set()

        for t in range(self.task_count):
            # keep 3–4 busy
            while len(active_vms) < 3:
                active_vms.add(random.randint(0, self.vm_count-1))

            vm_id = random.choice(list(active_vms))
            self.set_vm_busy(vm_id)

            time.sleep(random.uniform(0.4, 0.9))

            self.set_vm_free(vm_id)
            active_vms.remove(vm_id)

            self.completed += 1
            self.canvas.itemconfig(
                self.counter_text,
                text=f"Tasks Completed: {self.completed} / {self.task_count}"
            )

        self.root.after(0, self.finish_simulation)

    def set_vm_busy(self, vm_id):
        box, _ = self.vm_boxes[vm_id]
        self.canvas.itemconfig(box, fill="#ef4444")

    def set_vm_free(self, vm_id):
        box, _ = self.vm_boxes[vm_id]
        self.canvas.itemconfig(box, fill="#22c55e")

    # ---------- FINISH ----------

    def finish_simulation(self):
        self.canvas.itemconfig(
            self.status_text,
            text="Simulation Completed Successfully"
        )
        self.root.after(5000, self.root.destroy)



if __name__ == "__main__":
    FogVMSimulation(vm_count=20, task_count=80)
