import tkinter as tk
from tkinter import ttk, messagebox

# -----------------------------
# Data Structures
# -----------------------------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class StackLinkedList:
    def __init__(self):
        self.top = None

    def push(self, data):
        node = Node(data)
        node.next = self.top
        self.top = node

    def pop(self):
        if not self.top:
            return None
        data = self.top.data
        self.top = self.top.next
        return data

    def peek(self):
        return self.top.data if self.top else None

    def get_all(self):
        result = []
        current = self.top
        while current:
            result.append(current.data)
            current = current.next
        return result

class QueueLinkedList:
    def __init__(self):
        self.front = self.rear = None

    def enqueue(self, data):
        node = Node(data)
        if not self.rear:
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node

    def dequeue(self):
        if not self.front:
            return None
        data = self.front.data
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return data

    def get_all(self):
        result = []
        current = self.front
        while current:
            result.append(current.data)
            current = current.next
        return result

# -----------------------------
# GUI Application
# -----------------------------
class LinkedListVisualizer:
    BOX_W_STACK = 180
    BOX_W_QUEUE = 100
    BOX_H = 50
    STACK_TOP_MARGIN = 20
    STACK_SPACING = 80        # vertical space between stack boxes
    QUEUE_START_X = 40
    QUEUE_SPACING = 40        # horizontal space between queue boxes
    ANIM_DURATION = 220       # ms for animations (tweakable)
    ANIM_STEP_MS = 15

    def __init__(self, root):
        self.stack = StackLinkedList()
        self.queue = QueueLinkedList()
        self.animating = False
        self.buttons = []

        root.title("Stack & Queue Visualizer (Linked List)")
        root.state("zoomed")
        root.configure(bg="#121212")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", font=("Segoe UI", 13, "bold"), padding=8, background="#2196f3", foreground="black")
        style.configure("TLabel", font=("Segoe UI", 15), background="#121212", foreground="white")

        # Title
        title = tk.Label(root, text="STACK & QUEUE USING LINKED LIST",
                         font=("Times New Roman", 28, "bold", "underline"),
                         bg="#121212", fg="#f5f5f5")
        title.pack(pady=20)

        # Layout
        main_frame = tk.Frame(root, bg="#1e1e1e")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        main_frame.grid_rowconfigure(0, weight=1)
        main_frame.grid_columnconfigure(0, weight=1, uniform="group")
        main_frame.grid_columnconfigure(1, weight=1, uniform="group")

        # -----------------------------
        # Stack Section (Left)
        # -----------------------------
        stack_frame = tk.Frame(main_frame, bg="#1e1e1e", bd=2, relief="ridge")
        stack_frame.grid(row=0, column=0, padx=20, pady=10, sticky="nsew")

        stack_heading = tk.Label(stack_frame, text="STACK (Top → Bottom)",
                                 font=("Times New Roman", 20, "bold", "underline"),
                                 bg="#1e1e1e", fg="#64b5f6")
        stack_heading.pack(pady=15)

        self.stack_entry = ttk.Entry(stack_frame, font=("Segoe UI", 14), width=25)
        self.stack_entry.pack(pady=5)

        btn_stack = tk.Frame(stack_frame, bg="#1e1e1e")
        btn_stack.pack(pady=10)
        b_push = ttk.Button(btn_stack, text="Push", command=self.push_stack)
        b_pop  = ttk.Button(btn_stack, text="Pop", command=self.pop_stack)
        b_peek = ttk.Button(btn_stack, text="Peek", command=self.peek_stack)
        for b in (b_push, b_pop, b_peek):
            b.pack(side=tk.LEFT, padx=5)
            self.buttons.append(b)

        stack_canvas_frame = tk.Frame(stack_frame, bg="#1e1e1e")
        stack_canvas_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        self.stack_canvas = tk.Canvas(stack_canvas_frame, bg="#e3f2fd",
                                      highlightthickness=2, highlightbackground="#90caf9")
        self.stack_scrollbar = ttk.Scrollbar(stack_canvas_frame, orient="vertical",
                                             command=self.stack_canvas.yview)
        self.stack_canvas.configure(yscrollcommand=self.stack_scrollbar.set)

        self.stack_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.stack_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # redraw on resize so centering works
        self.stack_canvas.bind("<Configure>", lambda e: self.draw_stack())

        # -----------------------------
        # Queue Section (Right)
        # -----------------------------
        queue_frame = tk.Frame(main_frame, bg="#1e1e1e", bd=2, relief="ridge")
        queue_frame.grid(row=0, column=1, padx=20, pady=10, sticky="nsew")

        queue_heading = tk.Label(queue_frame, text="QUEUE (Front → Rear)",
                                 font=("Times New Roman", 20, "bold", "underline"),
                                 bg="#1e1e1e", fg="#81c784")
        queue_heading.pack(pady=15)

        self.queue_entry = ttk.Entry(queue_frame, font=("Segoe UI", 14), width=25)
        self.queue_entry.pack(pady=5)

        btn_queue = tk.Frame(queue_frame, bg="#1e1e1e")
        btn_queue.pack(pady=10)
        b_enq = ttk.Button(btn_queue, text="Enqueue", command=self.enqueue_queue)
        b_deq = ttk.Button(btn_queue, text="Dequeue", command=self.dequeue_queue)
        for b in (b_enq, b_deq):
            b.pack(side=tk.LEFT, padx=5)
            self.buttons.append(b)

        queue_canvas_frame = tk.Frame(queue_frame, bg="#1e1e1e")
        queue_canvas_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        self.queue_canvas = tk.Canvas(queue_canvas_frame, bg="#e8f5e9",
                                      highlightthickness=2, highlightbackground="#a5d6a7")
        self.queue_scrollbar = ttk.Scrollbar(queue_canvas_frame, orient="horizontal",
                                             command=self.queue_canvas.xview)
        self.queue_canvas.configure(xscrollcommand=self.queue_scrollbar.set)

        self.queue_canvas.pack(fill=tk.BOTH, expand=True)
        self.queue_scrollbar.pack(fill=tk.X)

        # redraw when queue canvas changes size
        self.queue_canvas.bind("<Configure>", lambda e: self.draw_queue())

        # initial draws
        self.draw_stack()
        self.draw_queue()

    # -----------------------------
    # Helpers
    # -----------------------------
    def disable_buttons(self):
        for b in self.buttons:
            b.state(["disabled"])

    def enable_buttons(self):
        for b in self.buttons:
            b.state(["!disabled"])

    def animate_move(self, canvas, tag, dx, dy, duration=None, on_done=None):
        if duration is None:
            duration = self.ANIM_DURATION
        steps = max(1, int(duration / self.ANIM_STEP_MS))
        step_dx = dx / steps
        step_dy = dy / steps
        i = 0
        def step():
            nonlocal i
            if i < steps:
                canvas.move(tag, step_dx, step_dy)
                canvas.update_idletasks()
                i += 1
                canvas.after(self.ANIM_STEP_MS, step)
            else:
                if on_done:
                    on_done()
        step()

    # -----------------------------
    # Position calculations
    # -----------------------------
    def get_stack_top_coords(self):
        canvas_w = max(self.stack_canvas.winfo_width(), 400)
        x = canvas_w // 2 - self.BOX_W_STACK // 2
        y = self.STACK_TOP_MARGIN
        return x, y

    def compute_stack_positions(self):
        items = self.stack.get_all()
        canvas_w = max(self.stack_canvas.winfo_width(), 400)
        x = canvas_w // 2 - self.BOX_W_STACK // 2
        y = self.STACK_TOP_MARGIN
        positions = []
        for _ in items:
            positions.append((x, y))
            y += self.BOX_H + (self.STACK_SPACING - self.BOX_H)
        return positions

    def compute_queue_positions(self):
        items = self.queue.get_all()
        canvas_w = max(self.queue_canvas.winfo_width(), 400)
        canvas_h = max(self.queue_canvas.winfo_height(), 200)
        y = canvas_h // 2 - self.BOX_H // 2
        x = self.QUEUE_START_X
        positions = []
        for _ in items:
            positions.append((x, y))
            x += self.BOX_W_QUEUE + self.QUEUE_SPACING
        return positions

    # -----------------------------
    # Drawing
    # -----------------------------
    def draw_stack(self):
        self.stack_canvas.delete("all")
        items = self.stack.get_all()
        pos = self.compute_stack_positions()
        for idx, item in enumerate(items):
            x, y = pos[idx]
            self.stack_canvas.create_rectangle(x, y, x + self.BOX_W_STACK, y + self.BOX_H,
                                               fill="#ffffff", outline="#1565c0", width=3)
            self.stack_canvas.create_text(x + self.BOX_W_STACK // 2, y + self.BOX_H // 2,
                                          text=str(item), font=("Segoe UI", 14, "bold"))
            # TOP pointer
            if idx == 0:
                self.stack_canvas.create_text(x - 20, y + self.BOX_H // 2,
                                              text="TOP →", font=("Arial", 12, "bold"),
                                              fill="red", anchor="e")
            # arrow between nodes (vertical)
            if idx != len(items) - 1:
                mid_x = x + self.BOX_W_STACK // 2
                self.stack_canvas.create_line(mid_x, y + self.BOX_H, mid_x, y + self.BOX_H + 20,
                                              arrow=tk.LAST, width=2, fill="#1565c0")
        bbox = self.stack_canvas.bbox("all")
        if bbox:
            self.stack_canvas.configure(scrollregion=bbox)

    def draw_queue(self):
        self.queue_canvas.delete("all")
        items = self.queue.get_all()
        pos = self.compute_queue_positions()
        for idx, item in enumerate(items):
            x, y = pos[idx]
            self.queue_canvas.create_rectangle(x, y, x + self.BOX_W_QUEUE, y + self.BOX_H,
                                               fill="#ffffff", outline="#2e7d32", width=3)
            self.queue_canvas.create_text(x + self.BOX_W_QUEUE // 2, y + self.BOX_H // 2,
                                          text=str(item), font=("Segoe UI", 14, "bold"))
            # FRONT pointer (below first)
            if idx == 0:
                self.queue_canvas.create_text(x + self.BOX_W_QUEUE // 2, y + self.BOX_H + 20,
                                             text="FRONT", font=("Arial", 12, "bold"),
                                             fill="blue")
            # REAR pointer (above last)
            if idx == len(items) - 1:
                self.queue_canvas.create_text(x + self.BOX_W_QUEUE // 2, y - 18,
                                             text="REAR", font=("Arial", 12, "bold"),
                                             fill="red")
            # arrows between nodes (horizontal)
            if idx != len(items) - 1:
                self.queue_canvas.create_line(x + self.BOX_W_QUEUE, y + self.BOX_H // 2,
                                              x + self.BOX_W_QUEUE + 20, y + self.BOX_H // 2,
                                              arrow=tk.LAST, width=2, fill="#2e7d32")
        bbox = self.queue_canvas.bbox("all")
        if bbox:
            self.queue_canvas.configure(scrollregion=bbox)

    # -----------------------------
    # Stack operations with animation
    # -----------------------------
    def push_stack(self):
        if self.animating:
            return
        data = self.stack_entry.get().strip()
        if not data:
            messagebox.showwarning("Input Error", "Enter a value to push.")
            return

        self.animating = True
        self.disable_buttons()

        # compute start and target for animation
        canvas_w = max(self.stack_canvas.winfo_width(), 400)
        start_x = canvas_w // 2 - self.BOX_W_STACK // 2
        start_y = -self.BOX_H - 10
        target_x, target_y = self.get_stack_top_coords()

        rect = self.stack_canvas.create_rectangle(start_x, start_y, start_x + self.BOX_W_STACK, start_y + self.BOX_H,
                                                  fill="#ffffff", outline="#1565c0", width=3, tags=("temp",))
        text = self.stack_canvas.create_text(start_x + self.BOX_W_STACK // 2, start_y + self.BOX_H // 2,
                                             text=str(data), font=("Segoe UI", 14, "bold"), tags=("temp",))

        def finish_push():
            # insert data and refresh final layout
            self.stack.push(data)
            self.stack_canvas.delete("temp")
            self.draw_stack()
            self.animating = False
            self.enable_buttons()

        dx = 0
        dy = target_y - start_y
        self.animate_move(self.stack_canvas, "temp", dx, dy, on_done=finish_push)

        self.stack_entry.delete(0, tk.END)

    def pop_stack(self):
        if self.animating:
            return
        if not self.stack.peek():
            messagebox.showwarning("Stack Empty", "Nothing to pop.")
            return

        self.animating = True
        self.disable_buttons()

        # compute top coordinates (where currently drawn top is)
        positions = self.compute_stack_positions()
        if not positions:
            self.animating = False
            self.enable_buttons()
            return
        x, y = positions[0]
        top_value = self.stack.peek()

        # overlay rectangle to animate out
        rect = self.stack_canvas.create_rectangle(x, y, x + self.BOX_W_STACK, y + self.BOX_H,
                                                  fill="#ffffff", outline="#1565c0", width=3, tags=("temp_out",))
        text = self.stack_canvas.create_text(x + self.BOX_W_STACK // 2, y + self.BOX_H // 2,
                                             text=str(top_value), font=("Segoe UI", 14, "bold"), tags=("temp_out",))

        # move it up & out
        dx = 0
        dy = - (y + self.BOX_H + 40)
        def finish_pop():
            popped = self.stack.pop()
            self.stack_canvas.delete("temp_out")
            self.draw_stack()
            self.animating = False
            self.enable_buttons()
            messagebox.showinfo("Pop", f"Popped: {popped}")

        self.animate_move(self.stack_canvas, "temp_out", dx, dy, on_done=finish_pop)

    def peek_stack(self):
        top = self.stack.peek()
        if top is not None:
            messagebox.showinfo("Peek", f"Top of Stack: {top}")
        else:
            messagebox.showwarning("Stack Empty", "Stack is empty.")

    # -----------------------------
    # Queue operations with animation
    # -----------------------------
    def enqueue_queue(self):
        if self.animating:
            return
        data = self.queue_entry.get().strip()
        if not data:
            messagebox.showwarning("Input Error", "Enter a value to enqueue.")
            return

        self.animating = True
        self.disable_buttons()

        canvas_w = max(self.queue_canvas.winfo_width(), 400)
        canvas_h = max(self.queue_canvas.winfo_height(), 200)

        # start off-canvas right
        start_x = canvas_w + self.BOX_W_QUEUE + 20
        # target position: if queue empty -> QUEUE_START_X else last position + spacing
        positions = self.compute_queue_positions()
        if positions:
            last_x, last_y = positions[-1]
            target_x = last_x + self.BOX_W_QUEUE + self.QUEUE_SPACING
            target_y = last_y
        else:
            target_x = self.QUEUE_START_X
            target_y = canvas_h // 2 - self.BOX_H // 2

        rect = self.queue_canvas.create_rectangle(start_x, target_y, start_x + self.BOX_W_QUEUE, target_y + self.BOX_H,
                                                  fill="#ffffff", outline="#2e7d32", width=3, tags=("tempq",))
        text = self.queue_canvas.create_text(start_x + self.BOX_W_QUEUE // 2, target_y + self.BOX_H // 2,
                                             text=str(data), font=("Segoe UI", 14, "bold"), tags=("tempq",))

        def finish_enqueue():
            self.queue.enqueue(data)
            self.queue_canvas.delete("tempq")
            self.draw_queue()
            self.animating = False
            self.enable_buttons()

        dx = target_x - start_x
        dy = 0
        self.animate_move(self.queue_canvas, "tempq", dx, dy, on_done=finish_enqueue)

        self.queue_entry.delete(0, tk.END)

    def dequeue_queue(self):
        if self.animating:
            return
        items = self.queue.get_all()
        if not items:
            messagebox.showwarning("Queue Empty", "Nothing to dequeue.")
            return

        self.animating = True
        self.disable_buttons()

        positions = self.compute_queue_positions()
        if not positions:
            self.animating = False
            self.enable_buttons()
            return
        x, y = positions[0]
        front_value = items[0]

        # overlay rectangle to animate out (left)
        rect = self.queue_canvas.create_rectangle(x, y, x + self.BOX_W_QUEUE, y + self.BOX_H,
                                                  fill="#ffffff", outline="#2e7d32", width=3, tags=("tempq_out",))
        text = self.queue_canvas.create_text(x + self.BOX_W_QUEUE // 2, y + self.BOX_H // 2,
                                             text=str(front_value), font=("Segoe UI", 14, "bold"), tags=("tempq_out",))

        dx = - (x + self.BOX_W_QUEUE + 40)
        dy = 0
        def finish_dequeue():
            val = self.queue.dequeue()
            self.queue_canvas.delete("tempq_out")
            self.draw_queue()
            self.animating = False
            self.enable_buttons()
            messagebox.showinfo("Dequeue", f"Dequeued: {val}")

        self.animate_move(self.queue_canvas, "tempq_out", dx, dy, on_done=finish_dequeue)


# -----------------------------
# Run the Application
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = LinkedListVisualizer(root)
    root.mainloop()