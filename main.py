"""
Text to JSON Generator - Main Application
A GUI application for converting text parameters to JSON format
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
import pyperclip

import text_generation
import image_generation
import video_generation


class TextToJSONApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Text to JSON Generator")
        self.root.geometry("1400x850")
        self.root.minsize(1200, 700)

        # Data storage for current inputs
        self.current_data = {}
        self.current_module = None
        self.mode_buttons = {}
        self.current_mode = None

        # Configure style
        self.setup_styles()

        # Create main layout
        self.create_widgets()

        # Load text mode by default
        self.load_mode('text')

    def setup_styles(self):
        """Configure custom styles for the application"""
        style = ttk.Style()
        style.theme_use('clam')

        # Modern color palette
        self.colors = {
            'primary': '#3498db',      # Blue
            'primary_dark': '#2980b9',
            'primary_light': '#5dade2',
            'secondary': '#2ecc71',    # Green
            'accent': '#e74c3c',       # Red
            'dark': '#2c3e50',
            'light': '#ecf0f1',
            'text': '#34495e',
            'border': '#bdc3c7',
            'bg': '#f8f9fa',
            'white': '#ffffff',
            'shadow': '#95a5a6'
        }

        # Configure styles
        style.configure('Title.TLabel',
                       font=('Segoe UI', 20, 'bold'),
                       foreground=self.colors['dark'],
                       background=self.colors['light'])

        style.configure('Subtitle.TLabel',
                       font=('Segoe UI', 11),
                       foreground=self.colors['text'],
                       background=self.colors['white'])

        style.configure('Category.TLabel',
                       font=('Segoe UI', 11, 'bold'),
                       foreground=self.colors['dark'])

        style.configure('Field.TLabel',
                       font=('Segoe UI', 10),
                       foreground=self.colors['text'])

        style.configure('Mode.TButton',
                       font=('Segoe UI', 10, 'bold'),
                       padding=12,
                       borderwidth=0)

        style.configure('Action.TButton',
                       font=('Segoe UI', 9, 'bold'),
                       padding=8)

        # Custom scrollbar styling
        style.configure("Custom.Vertical.TScrollbar",
                       background=self.colors['bg'],
                       troughcolor=self.colors['light'],
                       borderwidth=0,
                       arrowsize=14)

        style.map("Custom.Vertical.TScrollbar",
                 background=[('active', self.colors['primary_light']),
                            ('!active', self.colors['border'])])

    def create_widgets(self):
        """Create the main application widgets"""
        # Header with gradient effect
        header_frame = tk.Frame(self.root, bg=self.colors['light'], padx=30, pady=20)
        header_frame.pack(fill=tk.X)

        title_label = ttk.Label(header_frame,
                               text="✨ Text to JSON Generator",
                               style='Title.TLabel')
        title_label.pack()

        # Mode selection frame with modern design
        mode_frame = tk.Frame(self.root, bg=self.colors['bg'], padx=30, pady=20)
        mode_frame.pack(fill=tk.X)

        mode_label = tk.Label(mode_frame,
                            text="Select Generation Mode:",
                            font=('Segoe UI', 12, 'bold'),
                            bg=self.colors['bg'],
                            fg=self.colors['dark'])
        mode_label.pack(side=tk.LEFT, padx=(0, 25))

        # Create mode buttons with custom styling
        modes = [
            ('text', '📝 Text Generation', self.colors['primary']),
            ('image', '🖼️ Image Generation', self.colors['secondary']),
            ('video', '🎬 Video Generation', self.colors['accent'])
        ]

        for mode_key, mode_text, color in modes:
            btn = tk.Button(mode_frame,
                          text=mode_text,
                          font=('Segoe UI', 11, 'bold'),
                          bg=self.colors['white'],
                          fg=self.colors['text'],
                          activebackground=color,
                          activeforeground=self.colors['white'],
                          bd=0,
                          padx=20,
                          pady=12,
                          cursor='hand2',
                          relief=tk.FLAT,
                          command=lambda m=mode_key: self.load_mode(m))
            btn.pack(side=tk.LEFT, padx=5)
            self.mode_buttons[mode_key] = {'button': btn, 'color': color}

            # Hover effects
            btn.bind('<Enter>', lambda e, b=btn, c=color: self._on_button_hover(b, c))
            btn.bind('<Leave>', lambda e, b=btn: self._on_button_leave(b))

        # Main content area with modern styling
        main_container = tk.Frame(self.root, bg=self.colors['bg'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=30, pady=(0, 20))

        # Left panel - Input fields
        left_panel = tk.Frame(main_container, bg=self.colors['bg'])
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Create canvas with custom scrollbar for categories
        canvas_container = tk.Frame(left_panel, bg=self.colors['white'])
        canvas_container.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(canvas_container,
                               bg=self.colors['white'],
                               highlightthickness=0,
                               bd=0)

        # Custom beautiful scrollbar
        scrollbar = ttk.Scrollbar(canvas_container,
                                 orient="vertical",
                                 command=self.canvas.yview,
                                 style="Custom.Vertical.TScrollbar")

        self.scrollable_frame = tk.Frame(self.canvas, bg=self.colors['white'])

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(5, 0))

        # Bind mouse wheel
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        # Right panel - JSON output
        right_panel = tk.Frame(main_container, bg=self.colors['white'], width=450)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(20, 0))
        right_panel.pack_propagate(False)

        # JSON header
        json_header = tk.Frame(right_panel, bg=self.colors['white'], pady=10)
        json_header.pack(fill=tk.X)

        json_title = tk.Label(json_header,
                            text="📄 JSON Output",
                            font=('Segoe UI', 12, 'bold'),
                            bg=self.colors['white'],
                            fg=self.colors['dark'])
        json_title.pack()

        # JSON output with modern styling
        output_frame = tk.Frame(right_panel, bg=self.colors['dark'], padx=2, pady=2)
        output_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        self.json_output = scrolledtext.ScrolledText(output_frame,
                                                      wrap=tk.WORD,
                                                      font=('Consolas', 10),
                                                      bg='#1e272e',
                                                      fg='#00d2d3',
                                                      insertbackground='#00d2d3',
                                                      selectbackground='#3498db',
                                                      selectforeground='white',
                                                      bd=0,
                                                      padx=15,
                                                      pady=15)
        self.json_output.pack(fill=tk.BOTH, expand=True)

        # Action buttons with modern design
        button_frame = tk.Frame(right_panel, bg=self.colors['white'])
        button_frame.pack(fill=tk.X)

        copy_btn = tk.Button(button_frame,
                           text="📋 Copy to Clipboard",
                           font=('Segoe UI', 10, 'bold'),
                           bg=self.colors['primary'],
                           fg=self.colors['white'],
                           activebackground=self.colors['primary_dark'],
                           activeforeground=self.colors['white'],
                           bd=0,
                           padx=15,
                           pady=10,
                           cursor='hand2',
                           command=self.copy_to_clipboard)
        copy_btn.pack(side=tk.LEFT, padx=(0, 8), fill=tk.X, expand=True)

        clear_btn = tk.Button(button_frame,
                            text="🗑️ Clear All",
                            font=('Segoe UI', 10, 'bold'),
                            bg=self.colors['border'],
                            fg=self.colors['text'],
                            activebackground='#95a5a6',
                            activeforeground=self.colors['white'],
                            bd=0,
                            padx=15,
                            pady=10,
                            cursor='hand2',
                            command=self.clear_all)
        clear_btn.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Hover effects for action buttons
        copy_btn.bind('<Enter>', lambda e: copy_btn.config(bg=self.colors['primary_dark']))
        copy_btn.bind('<Leave>', lambda e: copy_btn.config(bg=self.colors['primary']))
        clear_btn.bind('<Enter>', lambda e: clear_btn.config(bg='#95a5a6'))
        clear_btn.bind('<Leave>', lambda e: clear_btn.config(bg=self.colors['border']))

    def _on_button_hover(self, button, color):
        """Handle button hover effect"""
        if button != self.mode_buttons.get(self.current_mode, {}).get('button'):
            button.config(bg=color, fg=self.colors['white'])

    def _on_button_leave(self, button):
        """Handle button leave effect"""
        if button != self.mode_buttons.get(self.current_mode, {}).get('button'):
            button.config(bg=self.colors['white'], fg=self.colors['text'])

    def _update_active_mode_button(self, mode):
        """Update the visual state of mode buttons"""
        for mode_key, mode_info in self.mode_buttons.items():
            btn = mode_info['button']
            color = mode_info['color']
            if mode_key == mode:
                btn.config(bg=color, fg=self.colors['white'], relief=tk.FLAT)
            else:
                btn.config(bg=self.colors['white'], fg=self.colors['text'], relief=tk.FLAT)

    def _on_mousewheel(self, event):
        """Handle mouse wheel scrolling"""
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

    def load_mode(self, mode):
        """Load the selected generation mode"""
        self.current_mode = mode
        self.current_data = {}

        # Update active button
        self._update_active_mode_button(mode)

        # Clear the scrollable frame
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        # Clear field entries
        if hasattr(self, 'field_entries'):
            self.field_entries = []

        # Load appropriate module
        if mode == 'text':
            self.current_module = text_generation
            categories = text_generation.get_text_categories()
            title = "📝 Text Generation Parameters"
            emoji = "📝"
        elif mode == 'image':
            self.current_module = image_generation
            categories = image_generation.get_image_categories()
            title = "🖼️ Image Generation Parameters"
            emoji = "🖼️"
        elif mode == 'video':
            self.current_module = video_generation
            categories = video_generation.get_video_categories()
            title = "🎬 Video Generation Parameters"
            emoji = "🎬"
        else:
            return

        # Display mode title with icon
        title_frame = tk.Frame(self.scrollable_frame, bg=self.colors['white'], pady=15)
        title_frame.pack(fill=tk.X, padx=25)

        title_label = tk.Label(title_frame,
                              text=title,
                              font=('Segoe UI', 16, 'bold'),
                              bg=self.colors['white'],
                              fg=self.colors['dark'])
        title_label.pack(anchor=tk.W)

        subtitle = tk.Label(title_frame,
                          text=f"Fill in the parameters below. All fields are optional.",
                          font=('Segoe UI', 9),
                          bg=self.colors['white'],
                          fg=self.colors['text'])
        subtitle.pack(anchor=tk.W, pady=(5, 0))

        # Create input fields for each category
        self.create_category_fields(categories)

        # Auto-generate initial JSON
        self.generate_json()

    def create_category_fields(self, categories):
        """Create input fields for all categories - VERY VERY WIDE inputs."""
        for idx, (category_name, category_info) in enumerate(categories.items()):
            # Card container for category
            card_frame = tk.Frame(self.scrollable_frame,
                                  bg=self.colors['bg'],
                                  padx=2,
                                  pady=2)
            card_frame.pack(fill=tk.X, padx=25, pady=(0, 15))

            # Inner white card
            category_frame = tk.Frame(card_frame,
                                      bg=self.colors['white'],
                                      padx=25,
                                      pady=20)
            category_frame.pack(fill=tk.X)

            # Header with icon and title
            icons = ['📋', '🎨', '📐', '👥', '🌐', '✨', '🎭', '⚙️', '🎬', '🎵']
            icon = icons[idx % len(icons)]
            category_label = tk.Label(category_frame,
                                      text=f"{icon} {category_name}",
                                      font=('Segoe UI', 12, 'bold'),
                                      bg=self.colors['white'],
                                      fg=self.colors['dark'])
            category_label.pack(anchor=tk.W)

            # Separator
            separator = tk.Frame(category_frame, height=2, bg=self.colors['border'])
            separator.pack(fill=tk.X, pady=(10, 15))

            # Initialize storage for this category
            self.current_data[category_name] = {}

            # Create each field: VERY SMALL label + VERY VERY WIDE entry
            for field_key, field_label in category_info['fields'].items():
                # Container uses pack for vertical layout but grid internally for horizontal split
                field_container = tk.Frame(category_frame, bg=self.colors['white'])
                field_container.pack(fill=tk.X, pady=6)

                # Configure grid columns: label (minimal), entry (maximum expansion)
                field_container.grid_columnconfigure(0, weight=0)  # label column - no expansion
                field_container.grid_columnconfigure(1, weight=1, minsize=500)  # entry column - EXPANDS FULLY

                # VERY compact label on the left (minimal width to maximize input space)
                label = tk.Label(field_container,
                                 text=field_label,
                                 font=('Segoe UI', 8, 'bold'),
                                 bg=self.colors['white'],
                                 fg=self.colors['text'],
                                 anchor=tk.W,
                                 width=8)  # VERY SMALL width = more space for input
                label.grid(row=0, column=0, padx=(0, 20), sticky='w')

                # Shadow frame to create depth around the entry - FILLS ALL AVAILABLE SPACE
                shadow_frame = tk.Frame(field_container,
                                        bg=self.colors['shadow'])
                shadow_frame.grid(row=0, column=1, sticky='ew')  # sticky='ew' = expand horizontally

                # Thin border inside shadow for focus effect
                entry_border = tk.Frame(shadow_frame,
                                        bg=self.colors['border'],
                                        padx=2,
                                        pady=2)
                entry_border.pack(fill=tk.BOTH, expand=True)

                # Entry background
                entry_bg = tk.Frame(entry_border, bg=self.colors['white'])
                entry_bg.pack(fill=tk.BOTH, expand=True)

                # StringVar for tracking changes
                entry_var = tk.StringVar()
                entry_var.trace('w', lambda *args: self.generate_json())

                # Entry itself: VERY WIDE with generous internal padding
                entry = tk.Entry(entry_bg,
                                 textvariable=entry_var,
                                 font=('Segoe UI', 10),
                                 bg=self.colors['white'],
                                 fg=self.colors['dark'],
                                 relief=tk.FLAT,
                                 bd=0,
                                 insertbackground=self.colors['primary'],
                                 insertwidth=2)
                entry.pack(fill=tk.X, expand=True, padx=15, pady=5)  # expand=True for MAXIMUM width

                # Focus handlers: change border + shadow colors
                def on_focus_in(e, border=entry_border, shadow=shadow_frame):
                    border.config(bg=self.colors['primary'])
                    shadow.config(bg=self.colors['primary_light'])

                def on_focus_out(e, border=entry_border, shadow=shadow_frame):
                    border.config(bg=self.colors['border'])
                    shadow.config(bg=self.colors['shadow'])

                entry.bind('<FocusIn>', on_focus_in)
                entry.bind('<FocusOut>', on_focus_out)

                # Hover handlers: subtle shadow change when hovering
                def on_hover(e, shadow=shadow_frame):
                    if e.widget != e.widget.focus_get():
                        shadow.config(bg=self.colors['border'])

                def on_leave(e, shadow=shadow_frame):
                    if e.widget != e.widget.focus_get():
                        shadow.config(bg=self.colors['shadow'])

                entry.bind('<Enter>', on_hover)
                entry.bind('<Leave>', on_leave)

                # Attach metadata for later collection
                entry._field_key = field_key
                entry._category_name = category_name
                entry._var = entry_var

                # Store entry references for JSON generation / clearing
                if not hasattr(self, 'field_entries'):
                    self.field_entries = []
                self.field_entries.append(entry)

        # Bottom padding so last card isn't flush to the bottom
        bottom_padding = tk.Frame(self.scrollable_frame, bg=self.colors['white'], height=30)
        bottom_padding.pack()

    def generate_json(self):
        """Generate JSON from current input values"""
        if not hasattr(self, 'field_entries'):
            return

        # Collect data from all fields
        data = {}
        for entry in self.field_entries:
            category = entry._category_name
            field_key = entry._field_key
            value = entry._var.get()

            if category not in data:
                data[category] = {}
            data[category][field_key] = value

        # Convert to JSON
        if self.current_module:
            json_output = self.current_module.convert_to_json(data)

            # Display in output panel
            self.json_output.delete(1.0, tk.END)
            self.json_output.insert(1.0, json_output)

    def copy_to_clipboard(self):
        """Copy JSON output to clipboard"""
        json_text = self.json_output.get(1.0, tk.END).strip()
        if json_text:
            pyperclip.copy(json_text)

    def clear_all(self):
        """Clear all input fields"""
        if hasattr(self, 'field_entries'):
            for entry in self.field_entries:
                entry._var.set('')
        self.generate_json()


def main():
    """Main application entry point"""
    root = tk.Tk()
    app = TextToJSONApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
