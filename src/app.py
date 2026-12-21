
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk

import cv2

from src.image_processing import (
    add_salt_pepper_noise,
    apply_median_filter,
    calculate_mse,
    calculate_psnr,
    recommend_filter_size
)


class MedianFilterApp:

    def __init__(self, root):

        self.root = root

        # Application configuration
        self.root.title("Digital Image Noise Reduction System")
        self.root.geometry("1280x800")
        self.root.minsize(1050, 700)

        # Application data
        self.original_image = None
        self.noisy_image = None
        self.noise_density_used = None
        self.filtered_image = None
        self.image_path = None

        # Keep references to displayed images
        self.preview_images = {}

        # Build interface
        self.setup_styles()
        self.create_interface()


    def setup_styles(self):

        # Application colour palette
        self.colors = {
            "background": "#F3F6FB",
            "surface": "#FFFFFF",
            "primary": "#2563EB",
            "primary_hover": "#1D4ED8",
            "text": "#172033",
            "secondary": "#64748B",
            "border": "#E2E8F0",
            "success": "#16A34A"
        }

        self.root.configure(
            bg=self.colors["background"]
        )

        style = ttk.Style()
        style.theme_use("clam")

        # General frames
        style.configure(
            "TFrame",
            background=self.colors["background"]
        )

        # General labels
        style.configure(
            "TLabel",
            background=self.colors["background"],
            foreground=self.colors["text"],
            font=("Segoe UI", 10)
        )

        # Main title
        style.configure(
            "Title.TLabel",
            background=self.colors["background"],
            foreground=self.colors["text"],
            font=("Segoe UI", 22, "bold")
        )

        # Subtitle
        style.configure(
            "Subtitle.TLabel",
            background=self.colors["background"],
            foreground=self.colors["secondary"],
            font=("Segoe UI", 10)
        )

        # Section panels
        style.configure(
            "Section.TLabelframe",
            background=self.colors["surface"],
            bordercolor=self.colors["border"],
            relief="solid"
        )

        style.configure(
            "Section.TLabelframe.Label",
            background=self.colors["background"],
            foreground=self.colors["text"],
            font=("Segoe UI", 11, "bold")
        )

        # General labelframes
        style.configure(
            "TLabelframe",
            background=self.colors["surface"],
            bordercolor=self.colors["border"]
        )

        style.configure(
            "TLabelframe.Label",
            background=self.colors["background"],
            foreground=self.colors["text"],
            font=("Segoe UI", 11, "bold")
        )

        # Primary action buttons
        style.configure(
            "Action.TButton",
            background=self.colors["primary"],
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            padding=10,
            borderwidth=0
        )

        style.map(
            "Action.TButton",
            background=[
                ("active", self.colors["primary_hover"]),
                ("pressed", "#1E40AF"),
                ("disabled", self.colors["border"])
            ],
            foreground=[
                ("disabled", self.colors["secondary"])
            ]
        )

        # Dropdown controls
        style.configure(
            "TCombobox",
            fieldbackground=self.colors["surface"],
            background=self.colors["surface"],
            foreground=self.colors["text"],
            padding=7
        )

        style.map(
            "TCombobox",
            fieldbackground=[
                ("readonly", self.colors["surface"])
            ],
            foreground=[
                ("readonly", self.colors["text"])
            ]
        )

        # Performance metrics
        style.configure(
            "Metric.TLabel",
            background=self.colors["surface"],
            foreground=self.colors["text"],
            font=("Segoe UI", 12, "bold")
        )

        print("\nAPPLICATION THEME DIAGNOSTICS")
        print("-" * 40)

        print("Active theme:", style.theme_use())

        print(
         "Root background:",
          self.root.cget("bg")
    )

        print(
       "Frame background:",
        style.lookup("TFrame", "background")
    )

        print(
      "Primary button background:",
      style.lookup("Action.TButton", "background")
   )

        print(
    "Label foreground:",
    style.lookup("TLabel", "foreground")
   )

    def apply_recommended_filter(self):

        if self.noisy_image is None:
         messagebox.showwarning(
            "Missing Noisy Image",
            "Please generate noise first."
        )
        return

        kernel_size = self.update_recommendation_display()

        if kernel_size is None:
         messagebox.showwarning(
            "Image Category Required",
            "Please select an image category first."
        )
        return

        current_density = int(
        self.noise_var.get().replace("%", "")
    )

        if self.noise_density_used != current_density:
         messagebox.showwarning(
            "Noise Density Mismatch",
            "Please generate noise again using the selected density."
        )
        return

    # Update the filter size selector
        self.filter_var.set(
        f"{kernel_size}x{kernel_size}"
    )

    # Apply the recommended filter
        self.apply_filter()

        if self.filtered_image is not None:
         self.status_label.config(
            text=(
                f"Experimental recommendation applied: "
                f"{kernel_size}x{kernel_size}"
            )
        )

    def update_recommendation_display(self, event=None):

        category = self.category_var.get()

        if category == "Select category":
            self.recommendation_label.config(
                text="Select Flowers, Building, or Leaves."
            )
            return None

        noise_percentage = int(
            self.noise_var.get().replace("%", "")
        )

        try:
            kernel_size = recommend_filter_size(
                category,
                noise_percentage
            )

            self.recommendation_label.config(
                text=(
                    f"Experimental recommendation: "
                    f"{kernel_size}x{kernel_size}\n"
                    "Based on previous validation results."
                )
            )

            return kernel_size

        except ValueError as error:

            self.recommendation_label.config(
                text=str(error)
            )

            return None

    def handle_noise_density_change(self, event=None):

        self.update_recommendation_display()

        if self.noisy_image is None:
            return

        self.noisy_image = None
        self.filtered_image = None
        self.noise_density_used = None

        for key in ["noisy", "filtered"]:

            label = self.preview_images[key]

            label.configure(
                image="",
                text="Generate noise again"
            )

            label.image = None

        self.filter_button.config(state="disabled")

        self.recommended_filter_button.config(
            state="disabled"
        )

        self.save_button.config(state="disabled")

        self.mse_label.config(
            text="MSE: Not calculated"
        )

        self.psnr_label.config(
            text="PSNR: Not calculated"
        )

        self.status_label.config(
            text="Noise density changed. Generate noise again."
        )

    def create_interface(self):

        # Main container
        main_frame = ttk.Frame(
            self.root,
            padding=20
        )

        main_frame.pack(
            fill="both",
            expand=True
        )

        # Application header
        header = ttk.Frame(main_frame)
        header.pack(fill="x", pady=(0, 15))

        ttk.Label(
            header,
            text="Digital Image Noise Reduction System",
            style="Title.TLabel"
        ).pack(anchor="w")

        ttk.Label(
            header,
            text="Digital Signal Processing | Group 4",
            style="Subtitle.TLabel"
        ).pack(anchor="w", pady=5)

        ttk.Separator(
            main_frame,
            orient="horizontal"
        ).pack(fill="x", pady=(0, 10))

     # Performance metrics
        self.create_metrics(main_frame)

    # Processing action toolbar
        self.create_action_bar(main_frame)

    # Main content area
        content = ttk.Frame(main_frame)

        content.pack(
            fill="both",
            expand=True,
            pady=(10, 0)
        )

        content.columnconfigure(1, weight=1)
        content.rowconfigure(0, weight=1)

        # Processing controls
        self.create_controls(content)

        # Image comparison area
        self.create_image_workspace(content)

        # Application status
        self.status_label = ttk.Label(
            main_frame,
            text="Ready. Please upload an image.",
            relief="sunken",
            anchor="w",
            padding=8
        )

        self.status_label.pack(
            fill="x",
            pady=(10, 0)
        )


    def create_controls(self, parent):

        controls = ttk.LabelFrame(
            parent,
            text="Processing Controls",
            style="Section.TLabelframe",
            padding=15
        )

        controls.grid(
            row=0,
            column=0,
            sticky="ns",
            padx=(0, 15)
        )

        # Upload button
        ttk.Label(
            controls,
            text="1. Image Input",
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", pady=(0, 10))

        self.upload_button = ttk.Button(
            controls,
            text="Upload Image",
            style="Action.TButton",
            command=self.upload_image
        )

        self.upload_button.pack(fill="x")

        # Image category selection
        ttk.Label(
       controls,
       text="2. Image Category"
       ).pack(anchor="w")

        self.category_var = tk.StringVar(
       value="Select category"
       )

        self.category_selector = ttk.Combobox(
       controls,
       textvariable=self.category_var,
       values=[
        "Select category",
        "Flowers",
        "Building",
        "Leaves"
    ],
       state="readonly"
  )

        self.category_selector.pack(
       fill="x",
       pady=(5, 10)
  )

        self.category_selector.bind(
       "<<ComboboxSelected>>",
        self.update_recommendation_display
   )

# Recommendation information
        self.recommendation_label = ttk.Label(
    controls,
    text="Select an image category to get a recommendation.",
    wraplength=220,
    justify="left"
)

        self.recommendation_label.pack(
    anchor="w",
    pady=(5, 15)
)

        ttk.Separator(
            controls,
            orient="horizontal"
        ).pack(fill="x", pady=20)

        # Noise density selection
        ttk.Label(
            controls,
            text="2. Noise Density"
        ).pack(anchor="w")

        self.noise_var = tk.StringVar(value="10%")

        self.noise_selector = ttk.Combobox(
            controls,
            textvariable=self.noise_var,
            values=["5%", "10%", "20%", "30%"],
            state="readonly"
        )

        self.noise_selector.bind(
    "<<ComboboxSelected>>",
    self.handle_noise_density_change
    )

        self.noise_selector.pack(
            fill="x",
            pady=(5, 15)
        )

        # Filter size selection
        ttk.Label(
            controls,
            text="3. Median Filter Size"
        ).pack(anchor="w")

        self.filter_var = tk.StringVar(value="3x3")

        self.filter_selector = ttk.Combobox(
            controls,
            textvariable=self.filter_var,
            values=["3x3", "5x5", "7x7"],
            state="readonly"
        )

        self.filter_selector.pack(
            fill="x",
            pady=(5, 15)
        )


    def create_action_bar(self, parent):

        actions = ttk.LabelFrame(
            parent,
            text="Processing Actions",
            padding=10
        )

        actions.pack(
            fill="x",
            pady=(10, 5)
        )

        # Generate Noise
        self.noise_button = ttk.Button(
            actions,
            text="Generate Noise",
            style="Action.TButton",
            command=self.generate_noise,
            state="disabled"
        )

        self.noise_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=6
        )

        # Apply Median Filter
        self.filter_button = ttk.Button(
            actions,
            text="Apply Median Filter",
            style="Action.TButton",
            command=self.apply_filter,
            state="disabled"
        )

        self.filter_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=6
        )

        # Apply experimentally recommended filter
        self.recommended_filter_button = ttk.Button(
        actions,
        text="Apply Recommended Filter",
        style="Action.TButton",
        command=self.apply_recommended_filter,
        state="disabled"
   )

        self.recommended_filter_button.pack(
    side="left",
    fill="x",
    expand=True,
    padx=6
    )

        # Save Restored Image
        self.save_button = ttk.Button(
            actions,
            text="Save Restored Image",
            style="Action.TButton",
            command=self.save_restored_image,
            state="disabled"
        )

        self.save_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=6
        )

    def create_image_workspace(self, parent):

        workspace = ttk.LabelFrame(
            parent,
            text="Image Comparison",
            style="Section.TLabelframe",
            padding=10
        )

        workspace.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        workspace.columnconfigure(
            (0, 1, 2),
            weight=1
        )

        workspace.rowconfigure(0, weight=1)

        preview_names = [
            ("original", "Original Image"),
            ("noisy", "Noisy Image"),
            ("filtered", "Restored Image")
        ]

        for index, (key, title) in enumerate(preview_names):

            panel = ttk.LabelFrame(
                workspace,
                text=title,
                padding=8
            )

            panel.grid(
                row=0,
                column=index,
                sticky="nsew",
                padx=5,
                pady=5
            )

            image_label = ttk.Label(
                panel,
                text="No image loaded",
                anchor="center",
                justify="center",
                wraplength=220
            )

            image_label.pack(
                fill="both",
                expand=True
            )

            self.preview_images[key] = image_label

    def create_metrics(self, parent):

        metrics = ttk.LabelFrame(
            parent,
            text="Image Quality Evaluation",
            padding=15
        )

        metrics.pack(
            fill="x",
            pady=(15, 0)
        )

        self.mse_label = ttk.Label(
            metrics,
            text="MSE: Not calculated"
        )

        self.mse_label.pack(
            side="left",
            padx=30
        )

        self.psnr_label = ttk.Label(
            metrics,
            text="PSNR: Not calculated"
        )

        self.psnr_label.pack(
            side="left",
            padx=30
        )

    def display_image(self, image, key):

        # Convert OpenCV BGR to RGB
        image_rgb = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2RGB
        )

        # Convert NumPy array to Pillow image
        pil_image = Image.fromarray(image_rgb)

        # Resize image for GUI preview
        pil_image.thumbnail((300, 350))

        # Convert to Tkinter-compatible image
        photo = ImageTk.PhotoImage(pil_image)

        # Find the appropriate preview panel
        label = self.preview_images[key]

        # Display image
        label.configure(
            image=photo,
            text=""
        )

        # Preserve image reference
        label.image = photo

    def generate_noise(self):

        if self.original_image is None:
            messagebox.showwarning(
                "Missing Image",
                "Please upload an image first."
            )
            return

        try:

            # Get noise density from GUI
            density = float(
                self.noise_var.get().replace("%", "")
            ) / 100

            # Generate noisy image
            self.noisy_image = add_salt_pepper_noise(
                self.original_image,
                density=density,
                seed=42
            )

            self.noise_density_used = int(round(density * 100))

            # Display noisy image
            self.display_image(
                self.noisy_image,
                "noisy"
            )

            # Reset previous filtered result
            self.filtered_image = None

            self.preview_images["filtered"].configure(
                image="",
                text="No image loaded"
            )

            self.preview_images["filtered"].image = None

            # Enable filter button
            self.filter_button.config(
                state="normal"
            )

            self.recommended_filter_button.config(
    state="normal"
)

            self.update_recommendation_display()

            # Disable save until filtering is completed
            self.save_button.config(
                state="disabled"
            )

            self.mse_label.config(
                text="MSE: Not calculated"
            )

            self.psnr_label.config(
                text="PSNR: Not calculated"
            )

            self.status_label.config(
                text=f"Salt-and-pepper noise generated: {density * 100:.0f}%"
            )

        except (ValueError, RuntimeError) as error:

            messagebox.showerror(
                "Noise Generation Error",
                str(error)
            )

    def apply_filter(self):

        if self.noisy_image is None:
            messagebox.showwarning(
                "Missing Noisy Image",
                "Please generate noise first."
            )
            return

        try:

            # Read selected filter size
            kernel_size = int(
                self.filter_var.get().split("x")[0]
            )

            # Apply median filtering
            self.filtered_image = apply_median_filter(
                self.noisy_image,
                kernel_size=kernel_size
            )

            # Display restored image
            self.display_image(
                self.filtered_image,
                "filtered"
            )

            # Calculate image quality
            mse = calculate_mse(
                self.original_image,
                self.filtered_image
            )

            psnr = calculate_psnr(mse)

            # Display MSE
            self.mse_label.config(
                text=f"MSE: {mse:.4f}"
            )

            # Display PSNR
            psnr_text = (
                "PSNR: Infinity"
                if psnr == float("inf")
                else f"PSNR: {psnr:.4f} dB"
            )

            self.psnr_label.config(
                text=psnr_text
            )

            # Enable save button
            self.save_button.config(
                state="normal"
            )

            self.status_label.config(
                text=f"Median filtering completed using {kernel_size}x{kernel_size} kernel."
            )

        except (ValueError, TypeError, cv2.error) as error:

            messagebox.showerror(
                "Filtering Error",
                str(error)
            )

    def save_restored_image(self):

        if self.filtered_image is None:
            messagebox.showwarning(
                "Missing Result",
                "Please apply median filtering first."
            )
            return

        file_path = filedialog.asksaveasfilename(
            title="Save Restored Image",
            defaultextension=".png",
            initialfile="restored_image.png",
            filetypes=[
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg"),
                ("All Files", "*.*")
            ]
        )

        if not file_path:
            return

        success = cv2.imwrite(
            file_path,
            self.filtered_image
        )

        if success:

            messagebox.showinfo(
                "Success",
                "Restored image saved successfully!"
            )

            self.status_label.config(
                text=f"Restored image saved: {file_path}"
            )

        else:

            messagebox.showerror(
                "Save Error",
                "Unable to save the restored image."
            )

    def upload_image(self):

        file_path = filedialog.askopenfilename(
            title="Select an Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp"),
                ("All files", "*.*")
            ]
        )

        if not file_path:
            return

        image = cv2.imread(file_path)

        if image is None:

            messagebox.showerror(
                "Image Error",
                "Unable to load the selected image."
            )

            return

        # Store original image
        self.original_image = image.copy()
        self.image_path = file_path

        # Reset old processing results
        self.noisy_image = None
        self.filtered_image = None
        self.noise_density_used = None

        # Display original
        self.display_image(
            self.original_image,
            "original"
        )

        # Clear noisy and restored panels
        for key in ["noisy", "filtered"]:

            label = self.preview_images[key]

            label.configure(
                image="",
                text="No image loaded"
            )

            label.image = None

        # Update button states
        self.noise_button.config(
            state="normal"
        )

        self.filter_button.config(
            state="disabled"
        )

        self.save_button.config(
            state="disabled"
        )

        self.recommended_filter_button.config(
    state="disabled"
)

        # Reset metrics
        self.mse_label.config(
            text="MSE: Not calculated"
        )

        self.psnr_label.config(
            text="PSNR: Not calculated"
        )

        self.status_label.config(
            text=f"Image loaded successfully: {file_path}"
        )


if __name__ == "__main__":

    root = tk.Tk()

    app = MedianFilterApp(root)

    root.mainloop()
