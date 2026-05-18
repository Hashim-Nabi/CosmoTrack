import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import subprocess
import sys
from datetime import datetime
import threading

try:
    from pymongo import MongoClient
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pymongo"])
    from pymongo import MongoClient


class CosmoTrackGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("CosmoTrack - Space Database Manager")
        self.root.geometry("1200x800")
        self.root.configure(bg='#0a0a1a')

        # Initialize MongoDB connection
        import os
        self.url = os.environ.get("MONGO_URI", "")
        try:
            self.client = MongoClient(self.url)
            self.db = self.client["CosmoDB"]
        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to connect to MongoDB: {str(e)}")
            return

        self.collections = {
            "Astronauts": "Astronauts",
            "Missions": "Missions",
            "Spacecrafts": "Spacecrafts",
            "SpaceStations": "SpaceStations",
            "Planets": "Planets",
            "Agencies": "Agencies"
        }

        self.setup_styles()
        self.create_main_interface()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')

        style.configure('Title.TLabel',
                        background='#0a0a1a',
                        foreground='#00ffff',
                        font=('Arial', 20, 'bold'))

        style.configure('Heading.TLabel',
                        background='#0a0a1a',
                        foreground='#ffffff',
                        font=('Arial', 12, 'bold'))

        style.configure('Space.TButton',
                        background='#1a1a3a',
                        foreground='#ffffff',
                        font=('Arial', 10, 'bold'),
                        borderwidth=2)

        style.map('Space.TButton',
                  background=[('active', '#3a3a5a')],
                  foreground=[('active', '#00ffff')])

        style.configure('Space.TFrame',
                        background='#0a0a1a',
                        borderwidth=2,
                        relief='solid')

    def create_main_interface(self):
        title_frame = tk.Frame(self.root, bg='#0a0a1a', height=80)
        title_frame.pack(fill='x', padx=20, pady=10)
        title_frame.pack_propagate(False)

        title_label = ttk.Label(title_frame, text="🚀 CosmoTrack - Space Database Manager", style='Title.TLabel')
        title_label.pack(expand=True)

        main_frame = tk.Frame(self.root, bg='#0a0a1a')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)

        nav_frame = tk.Frame(main_frame, bg='#1a1a3a', width=250)
        nav_frame.pack(side='left', fill='y', padx=(0, 10))
        nav_frame.pack_propagate(False)

        nav_title = ttk.Label(nav_frame, text="Navigation", style='Heading.TLabel')
        nav_title.pack(pady=20)

        nav_buttons = [
            ("🧑‍🚀 CRUD Operations", self.show_crud_operations),
            ("📊 Query Reports", self.show_query_reports),
            ("🔍 Search Documents", self.show_search_interface),
            ("📈 Database Stats", self.show_db_stats)
        ]

        for text, command in nav_buttons:
            btn = ttk.Button(nav_frame, text=text, command=command, style='Space.TButton', width=25)
            btn.pack(pady=5, padx=20, fill='x')

        self.content_frame = tk.Frame(main_frame, bg='#0a0a1a')
        self.content_frame.pack(side='right', fill='both', expand=True)

        self.show_welcome()

    def clear_content_frame(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_welcome(self):
        self.clear_content_frame()

        welcome_frame = tk.Frame(self.content_frame, bg='#0a0a1a')
        welcome_frame.pack(fill='both', expand=True)

        welcome_text = """
        🌌 Welcome to CosmoTrack Database Manager 🌌

        Your comprehensive space exploration database system.

        Features:
        • Manage Astronauts, Missions, Spacecrafts, and more
        • Advanced search and filtering capabilities
        • Comprehensive reporting and analytics
        • Real-time database statistics

        Select an option from the navigation panel to get started!
        """

        welcome_label = tk.Label(welcome_frame, text=welcome_text,
                                 bg='#0a0a1a', fg='#ffffff',
                                 font=('Arial', 14), justify='center')
        welcome_label.pack(expand=True)

    def show_crud_operations(self):
        self.clear_content_frame()

        crud_frame = tk.Frame(self.content_frame, bg='#0a0a1a')
        crud_frame.pack(fill='both', expand=True, padx=20, pady=20)

        title = ttk.Label(crud_frame, text="CRUD Operations", style='Heading.TLabel')
        title.pack(pady=20)

        collection_frame = tk.Frame(crud_frame, bg='#0a0a1a')
        collection_frame.pack(fill='x', pady=10)

        tk.Label(collection_frame, text="Select Collection:",
                 bg='#0a0a1a', fg='#ffffff', font=('Arial', 12)).pack(side='left')

        self.collection_var = tk.StringVar()
        collection_combo = ttk.Combobox(collection_frame, textvariable=self.collection_var,
                                        values=list(self.collections.keys()), state='readonly')
        collection_combo.pack(side='left', padx=10)
        collection_combo.set("Astronauts")

        buttons_frame = tk.Frame(crud_frame, bg='#0a0a1a')
        buttons_frame.pack(pady=20)

        crud_buttons = [
            ("➕ Create Document", self.show_create_form),
            ("📖 Read Documents", self.show_read_documents),
            ("✏️ Update Document", self.show_update_form),
            ("🗑️ Delete Document", self.show_delete_form)
        ]

        for i, (text, command) in enumerate(crud_buttons):
            btn = ttk.Button(buttons_frame, text=text, command=command, style='Space.TButton')
            btn.grid(row=i // 2, column=i % 2, padx=10, pady=5, sticky='ew')

        buttons_frame.grid_columnconfigure(0, weight=1)
        buttons_frame.grid_columnconfigure(1, weight=1)

    def show_create_form(self):
        if not self.collection_var.get():
            messagebox.showwarning("Warning", "Please select a collection first!")
            return

        collection_name = self.collection_var.get()

        form_window = tk.Toplevel(self.root)
        form_window.title(f"Create {collection_name}")
        form_window.geometry("500x600")
        form_window.configure(bg='#0a0a1a')
        form_window.transient(self.root)
        form_window.grab_set()

        canvas = tk.Canvas(form_window, bg='#0a0a1a')
        scrollbar = ttk.Scrollbar(form_window, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#0a0a1a')

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        title = tk.Label(scrollable_frame, text=f"Create New {collection_name[:-1]}",
                         bg='#0a0a1a', fg='#00ffff', font=('Arial', 16, 'bold'))
        title.pack(pady=20)

        self.form_fields = {}

        if collection_name == "Astronauts":
            self.create_astronaut_form(scrollable_frame)
        elif collection_name == "Missions":
            self.create_mission_form(scrollable_frame)
        elif collection_name == "Spacecrafts":
            self.create_spacecraft_form(scrollable_frame)
        elif collection_name == "SpaceStations":
            self.create_space_station_form(scrollable_frame)
        elif collection_name == "Planets":
            self.create_planet_form(scrollable_frame)
        elif collection_name == "Agencies":
            self.create_agency_form(scrollable_frame)

        submit_btn = ttk.Button(scrollable_frame, text="Create Document",
                                command=lambda: self.submit_create_form(collection_name, form_window),
                                style='Space.TButton')
        submit_btn.pack(pady=20)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def create_form_field(self, parent, label_text, field_name, field_type="entry"):
        frame = tk.Frame(parent, bg='#0a0a1a')
        frame.pack(fill='x', padx=20, pady=5)

        label = tk.Label(frame, text=label_text, bg='#0a0a1a', fg='#ffffff',
                         font=('Arial', 10), width=20, anchor='w')
        label.pack(side='left')

        if field_type == "entry":
            entry = tk.Entry(frame, bg='#1a1a3a', fg='#ffffff', font=('Arial', 10))
            entry.pack(side='right', fill='x', expand=True)
            self.form_fields[field_name] = entry
        elif field_type == "text":
            text = tk.Text(frame, bg='#1a1a3a', fg='#ffffff', font=('Arial', 10), height=3)
            text.pack(side='right', fill='x', expand=True)
            self.form_fields[field_name] = text
        elif field_type == "combobox":
            combo = ttk.Combobox(frame, state='readonly')
            combo.pack(side='right', fill='x', expand=True)
            self.form_fields[field_name] = combo

    def create_astronaut_form(self, parent):
        self.create_form_field(parent, "First Name:", "first_name")
        self.create_form_field(parent, "Last Name:", "last_name")
        self.create_form_field(parent, "Date of Birth (YYYY-MM-DD):", "date_of_birth")
        self.create_form_field(parent, "Rank:", "rank")
        self.create_form_field(parent, "Nationality:", "nationality")
        self.create_form_field(parent, "Agency:", "agency")
        self.create_form_field(parent, "Currently in Space (True/False):", "currently_in_space")

    def create_mission_form(self, parent):
        self.create_form_field(parent, "Mission Name:", "mission_name")
        self.create_form_field(parent, "Launch Date (YYYY-MM-DD):", "launch_date")
        self.create_form_field(parent, "Duration (days):", "duration_days")
        self.create_form_field(parent, "Agency:", "agency")
        self.create_form_field(parent, "Spacecraft:", "spacecraft")
        self.create_form_field(parent, "Astronauts (comma-separated):", "astronauts", "text")

    def create_spacecraft_form(self, parent):
        self.create_form_field(parent, "Spacecraft Name:", "SpacecraftName")
        self.create_form_field(parent, "Launch Date (YYYY-MM-DD):", "LaunchDate")
        self.create_form_field(parent, "Status:", "Status")
        self.create_form_field(parent, "Agency:", "AgencyID")

    def create_space_station_form(self, parent):
        self.create_form_field(parent, "Station Name:", "StationName")
        self.create_form_field(parent, "Launch Date (DD/MM/YYYY):", "LaunchDate")
        self.create_form_field(parent, "Status:", "Status")
        self.create_form_field(parent, "Orbit Type:", "OrbitType")
        self.create_form_field(parent, "Altitude (km):", "Altitude_km")
        self.create_form_field(parent, "Capacity:", "Capacity")

    def create_planet_form(self, parent):
        self.create_form_field(parent, "Planet Name:", "Name")
        self.create_form_field(parent, "Type:", "Type")
        self.create_form_field(parent, "Distance from Sun (AU):", "DistanceFromSun_AU")
        self.create_form_field(parent, "Number of Moons:", "Has_Moons")
        self.create_form_field(parent, "Atmosphere:", "Atmosphere")

    def create_agency_form(self, parent):
        self.create_form_field(parent, "Agency Name:", "name")
        self.create_form_field(parent, "Country:", "country")

    def submit_create_form(self, collection_name, window):
        try:
            doc = {}

            for field_name, widget in self.form_fields.items():
                if isinstance(widget, tk.Text):
                    value = widget.get("1.0", tk.END).strip()
                else:
                    value = widget.get().strip()

                if field_name in ["Altitude_km", "Capacity", "Has_Moons"]:
                    value = int(value) if value else 0
                elif field_name == "DistanceFromSun_AU":
                    value = float(value) if value else 0.0
                elif field_name == "astronauts" and value:
                    value = [name.strip().lower() for name in value.split(",")]
                elif field_name in ["agency", "spacecraft"] and value:
                    value = value.lower()

                doc[field_name] = value

            if collection_name == "Astronauts":
                doc["_id"] = f"{doc['first_name'].lower()} {doc['last_name'].lower()}"
            elif collection_name == "Missions":
                doc["_id"] = doc["mission_name"].lower()
            elif collection_name == "Spacecrafts":
                doc["_id"] = doc["SpacecraftName"].lower()
            elif collection_name == "SpaceStations":
                doc["_id"] = doc["StationName"].lower()
            elif collection_name == "Planets":
                doc["_id"] = doc["Name"].lower()
            elif collection_name == "Agencies":
                doc["_id"] = doc["name"].lower()

            self.db[collection_name].insert_one(doc)
            messagebox.showinfo("Success", f"{collection_name[:-1]} created successfully!")
            window.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to create document: {str(e)}")

    def show_read_documents(self):
        if not self.collection_var.get():
            messagebox.showwarning("Warning", "Please select a collection first!")
            return

        collection_name = self.collection_var.get()

        results_window = tk.Toplevel(self.root)
        results_window.title(f"View {collection_name}")
        results_window.geometry("800x600")
        results_window.configure(bg='#0a0a1a')

        text_frame = tk.Frame(results_window, bg='#0a0a1a')
        text_frame.pack(fill='both', expand=True, padx=20, pady=20)

        text_area = scrolledtext.ScrolledText(text_frame, bg='#1a1a3a', fg='#ffffff',
                                              font=('Consolas', 10), wrap=tk.WORD)
        text_area.pack(fill='both', expand=True)

        def load_documents():
            try:
                documents = list(self.db[collection_name].find())
                if documents:
                    for i, doc in enumerate(documents, 1):
                        text_area.insert(tk.END, f"--- Document {i} ---\n")
                        for key, value in doc.items():
                            text_area.insert(tk.END, f"{key}: {value}\n")
                        text_area.insert(tk.END, "\n")
                else:
                    text_area.insert(tk.END, "No documents found in this collection.")
            except Exception as e:
                text_area.insert(tk.END, f"Error loading documents: {str(e)}")

        threading.Thread(target=load_documents, daemon=True).start()

    def show_update_form(self):
        if not self.collection_var.get():
            messagebox.showwarning("Warning", "Please select a collection first!")
            return

        update_window = tk.Toplevel(self.root)
        update_window.title("Update Document")
        update_window.geometry("400x300")
        update_window.configure(bg='#0a0a1a')
        update_window.transient(self.root)
        update_window.grab_set()

        tk.Label(update_window, text="Update Document", bg='#0a0a1a', fg='#00ffff',
                 font=('Arial', 16, 'bold')).pack(pady=20)

        tk.Label(update_window, text="Search Field:", bg='#0a0a1a', fg='#ffffff').pack()
        search_field = tk.Entry(update_window, bg='#1a1a3a', fg='#ffffff')
        search_field.pack(pady=5, padx=20, fill='x')

        tk.Label(update_window, text="Search Value:", bg='#0a0a1a', fg='#ffffff').pack()
        search_value = tk.Entry(update_window, bg='#1a1a3a', fg='#ffffff')
        search_value.pack(pady=5, padx=20, fill='x')

        tk.Label(update_window, text="Update Field:", bg='#0a0a1a', fg='#ffffff').pack()
        update_field = tk.Entry(update_window, bg='#1a1a3a', fg='#ffffff')
        update_field.pack(pady=5, padx=20, fill='x')

        tk.Label(update_window, text="New Value:", bg='#0a0a1a', fg='#ffffff').pack()
        update_value = tk.Entry(update_window, bg='#1a1a3a', fg='#ffffff')
        update_value.pack(pady=5, padx=20, fill='x')

        def perform_update():
            try:
                collection = self.db[self.collection_var.get()]
                result = collection.update_many(
                    {search_field.get(): search_value.get()},
                    {"$set": {update_field.get(): update_value.get()}}
                )
                messagebox.showinfo("Success", f"{result.modified_count} document(s) updated!")
                update_window.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Update failed: {str(e)}")

        ttk.Button(update_window, text="Update", command=perform_update,
                   style='Space.TButton').pack(pady=20)

    def show_delete_form(self):
        if not self.collection_var.get():
            messagebox.showwarning("Warning", "Please select a collection first!")
            return

        delete_window = tk.Toplevel(self.root)
        delete_window.title("Delete Document")
        delete_window.geometry("300x200")
        delete_window.configure(bg='#0a0a1a')
        delete_window.transient(self.root)
        delete_window.grab_set()

        tk.Label(delete_window, text="Delete Document", bg='#0a0a1a', fg='#ff4444',
                 font=('Arial', 16, 'bold')).pack(pady=20)

        tk.Label(delete_window, text="Field:", bg='#0a0a1a', fg='#ffffff').pack()
        field_entry = tk.Entry(delete_window, bg='#1a1a3a', fg='#ffffff')
        field_entry.pack(pady=5, padx=20, fill='x')

        tk.Label(delete_window, text="Value:", bg='#0a0a1a', fg='#ffffff').pack()
        value_entry = tk.Entry(delete_window, bg='#1a1a3a', fg='#ffffff')
        value_entry.pack(pady=5, padx=20, fill='x')

        def perform_delete():
            if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this document?"):
                try:
                    collection = self.db[self.collection_var.get()]
                    result = collection.delete_many({field_entry.get(): value_entry.get()})
                    messagebox.showinfo("Success", f"{result.deleted_count} document(s) deleted!")
                    delete_window.destroy()
                except Exception as e:
                    messagebox.showerror("Error", f"Delete failed: {str(e)}")

        ttk.Button(delete_window, text="Delete", command=perform_delete,
                   style='Space.TButton').pack(pady=20)

    def show_query_reports(self):
        self.clear_content_frame()

        reports_frame = tk.Frame(self.content_frame, bg='#0a0a1a')
        reports_frame.pack(fill='both', expand=True, padx=20, pady=20)

        title = ttk.Label(reports_frame, text="Query Reports", style='Heading.TLabel')
        title.pack(pady=20)

        reports = [
            ("👥 Astronaut Age Range", self.run_astronaut_age_range),
            ("🏢 Independent Astronauts", self.run_independent_astronauts),
            ("🚀 Astronauts Mission Count", self.run_astronauts_mission_count),
            ("📊 Average Age of Astronauts", self.run_average_age),
            ("🌍 Total Missions per Country", self.run_missions_per_country),
            ("🏆 Top Agencies by Astronaut Count", self.run_top_agencies),
            ("🌎 Most Common Astronaut Nationality", self.run_common_nationality)
        ]

        buttons_frame = tk.Frame(reports_frame, bg='#0a0a1a')
        buttons_frame.pack(pady=20)

        for i, (text, command) in enumerate(reports):
            btn = ttk.Button(buttons_frame, text=text, command=command, style='Space.TButton')
            btn.grid(row=i // 2, column=i % 2, padx=10, pady=5, sticky='ew')

        for i in range(2):
            buttons_frame.grid_columnconfigure(i, weight=1)

        self.results_frame = tk.Frame(reports_frame, bg='#0a0a1a')
        self.results_frame.pack(fill='both', expand=True, pady=20)

    def show_results(self, title, results):

        for widget in self.results_frame.winfo_children():
            widget.destroy()

        tk.Label(self.results_frame, text=title, bg='#0a0a1a', fg='#00ffff',
                 font=('Arial', 14, 'bold')).pack(pady=10)

        text_area = scrolledtext.ScrolledText(self.results_frame, bg='#1a1a3a', fg='#ffffff',
                                              font=('Consolas', 10), height=15)
        text_area.pack(fill='both', expand=True)

        for result in results:
            text_area.insert(tk.END, f"{result}\n")

    def run_astronaut_age_range(self):
        try:
            pipeline = [
                {
                    "$facet": {
                        "Youngest": [
                            {"$sort": {"date_of_birth": -1}},
                            {"$limit": 1}
                        ],
                        "Oldest": [
                            {"$sort": {"date_of_birth": 1}},
                            {"$limit": 1}
                        ]
                    }
                }
            ]

            result = list(self.db.Astronauts.aggregate(pipeline))
            if result and result[0]["Youngest"] and result[0]["Oldest"]:
                youngest = result[0]["Youngest"][0]
                oldest = result[0]["Oldest"][0]

                results = [
                    f"Youngest Astronaut: {youngest['first_name']} {youngest['last_name']} (DOB: {youngest['date_of_birth']})",
                    f"Oldest Astronaut: {oldest['first_name']} {oldest['last_name']} (DOB: {oldest['date_of_birth']})"
                ]
            else:
                results = ["No astronaut data found."]

            self.show_results("Astronaut Age Range", results)
        except Exception as e:
            messagebox.showerror("Error", f"Query failed: {str(e)}")

    def run_independent_astronauts(self):
        try:
            results = list(self.db.Astronauts.find({"agency": None}, {"_id": 1, "first_name": 1, "last_name": 1}))
            if results:
                formatted_results = [f"{doc.get('first_name', '')} {doc.get('last_name', '')} (ID: {doc['_id']})" for
                                     doc in results]
            else:
                formatted_results = ["No independent astronauts found."]
            self.show_results("Independent Astronauts", formatted_results)
        except Exception as e:
            messagebox.showerror("Error", f"Query failed: {str(e)}")

    def run_astronauts_mission_count(self):
        try:
            pipeline = [
                {
                    "$lookup": {
                        "from": "Missions",
                        "localField": "_id",
                        "foreignField": "astronauts",
                        "as": "missions"
                    }
                },
                {
                    "$project": {
                        "_id": 0,
                        "First_Name": "$first_name",
                        "Last_Name": "$last_name",
                        "Mission_Count": {"$size": "$missions"}
                    }
                },
                {
                    "$sort": {"Mission_Count": -1}
                }
            ]
            results = list(self.db.Astronauts.aggregate(pipeline))
            formatted_results = [f"{doc['First_Name']} {doc['Last_Name']}: {doc['Mission_Count']} missions" for doc in
                                 results]
            self.show_results("Astronauts Mission Count", formatted_results)
        except Exception as e:
            messagebox.showerror("Error", f"Query failed: {str(e)}")

    def run_average_age(self):
        try:
            pipeline = [
                {
                    "$addFields": {
                        "age": {
                            "$dateDiff": {
                                "startDate": "$date_of_birth",
                                "endDate": "$$NOW",
                                "unit": "year"
                            }
                        }
                    }
                },
                {
                    "$group": {
                        "_id": None,
                        "AverageAge": {"$avg": "$age"}
                    }
                }
            ]
            results = list(self.db.Astronauts.aggregate(pipeline))
            if results:
                avg_age = round(results[0]["AverageAge"], 2)
                formatted_results = [f"Average Age of Astronauts: {avg_age} years"]
            else:
                formatted_results = ["No astronaut data found."]
            self.show_results("Average Age of Astronauts", formatted_results)
        except Exception as e:
            messagebox.showerror("Error", f"Query failed: {str(e)}")

    def run_missions_per_country(self):
        try:
            pipeline = [
                {
                    "$unwind": "$astronauts"
                },
                {
                    "$lookup": {
                        "from": "Astronauts",
                        "localField": "astronauts",
                        "foreignField": "_id",
                        "as": "astronaut_info"
                    }
                },
                {
                    "$unwind": "$astronaut_info"
                },
                {
                    "$group": {
                        "_id": "$astronaut_info.nationality",
                        "TotalMissions": {"$sum": 1}
                    }
                },
                {
                    "$project": {
                        "_id": 0,
                        "Country": "$_id",
                        "TotalMissions": 1
                    }
                },
                {
                    "$sort": {"TotalMissions": -1}
                }
            ]
            results = list(self.db.Missions.aggregate(pipeline))
            formatted_results = [f"{doc['Country']}: {doc['TotalMissions']} missions" for doc in results]
            self.show_results("Total Missions per Country", formatted_results)
        except Exception as e:
            messagebox.showerror("Error", f"Query failed: {str(e)}")

    def run_top_agencies(self):
        try:
            pipeline = [
                {
                    "$lookup": {
                        "from": "Agencies",
                        "localField": "agency",
                        "foreignField": "Name",
                        "as": "agency_info"
                    }
                },
                {"$unwind": "$agency_info"},
                {
                    "$group": {
                        "_id": "$agency_info.Name",
                        "AstronautCount": {"$sum": 1}
                    }
                },
                {
                    "$project": {
                        "_id": 0,
                        "Agency": "$_id",
                        "AstronautCount": 1
                    }
                },
                {"$sort": {"AstronautCount": -1}}
            ]
            results = list(self.db.Astronauts.aggregate(pipeline))
            formatted_results = [f"{doc['Agency']}: {doc['AstronautCount']} astronauts" for doc in results]
            self.show_results("Top Agencies by Astronaut Count", formatted_results)
        except Exception as e:
            messagebox.showerror("Error", f"Query failed: {str(e)}")

    def run_common_nationality(self):
        try:
            pipeline = [
                {
                    "$group": {
                        "_id": "$nationality",
                        "Count": {"$sum": 1}
                    }
                },
                {"$sort": {"Count": -1}},
                {"$limit": 1},
                {
                    "$project": {
                        "_id": 0,
                        "MostCommonNationality": "$_id",
                        "Count": 1
                    }
                }
            ]
            results = list(self.db.Astronauts.aggregate(pipeline))
            if results:
                formatted_results = [
                    f"Most Common Nationality: {results[0]['MostCommonNationality']} ({results[0]['Count']} astronauts)"]
            else:
                formatted_results = ["No nationality data found."]
            self.show_results("Most Common Astronaut Nationality", formatted_results)
        except Exception as e:
            messagebox.showerror("Error", f"Query failed: {str(e)}")

    def show_search_interface(self):
        self.clear_content_frame()

        search_frame = tk.Frame(self.content_frame, bg='#0a0a1a')
        search_frame.pack(fill='both', expand=True, padx=20, pady=20)

        title = ttk.Label(search_frame, text="🔍 Advanced Search", style='Heading.TLabel')
        title.pack(pady=20)

        collection_frame = tk.Frame(search_frame, bg='#0a0a1a')
        collection_frame.pack(fill='x', pady=10)

        tk.Label(collection_frame, text="Collection:", bg='#0a0a1a', fg='#ffffff',
                 font=('Arial', 12)).pack(side='left')

        self.search_collection_var = tk.StringVar()
        search_collection_combo = ttk.Combobox(collection_frame, textvariable=self.search_collection_var,
                                               values=list(self.collections.keys()), state='readonly')
        search_collection_combo.pack(side='left', padx=10)
        search_collection_combo.set("Astronauts")

        criteria_frame = tk.LabelFrame(search_frame, text="Search Criteria", bg='#0a0a1a',
                                       fg='#ffffff', font=('Arial', 12, 'bold'))
        criteria_frame.pack(fill='x', pady=20)

        tk.Label(criteria_frame, text="Field Name:", bg='#0a0a1a', fg='#ffffff').grid(row=0, column=0, sticky='w',
                                                                                      padx=5, pady=5)
        self.search_field = tk.Entry(criteria_frame, bg='#1a1a3a', fg='#ffffff')
        self.search_field.grid(row=0, column=1, padx=5, pady=5, sticky='ew')

        tk.Label(criteria_frame, text="Condition:", bg='#0a0a1a', fg='#ffffff').grid(row=0, column=2, sticky='w',
                                                                                     padx=5, pady=5)
        self.search_condition = ttk.Combobox(criteria_frame, values=["eq", "gt", "lt", "gte", "lte", "ne", "regex"],
                                             state='readonly')
        self.search_condition.grid(row=0, column=3, padx=5, pady=5, sticky='ew')
        self.search_condition.set("eq")

        tk.Label(criteria_frame, text="Value:", bg='#0a0a1a', fg='#ffffff').grid(row=1, column=0, sticky='w', padx=5,
                                                                                 pady=5)
        self.search_value = tk.Entry(criteria_frame, bg='#1a1a3a', fg='#ffffff')
        self.search_value.grid(row=1, column=1, columnspan=2, padx=5, pady=5, sticky='ew')

        search_btn = ttk.Button(criteria_frame, text="🔍 Search", command=self.perform_search, style='Space.TButton')
        search_btn.grid(row=1, column=3, padx=5, pady=5)

        criteria_frame.grid_columnconfigure(1, weight=1)
        criteria_frame.grid_columnconfigure(2, weight=1)

        self.search_results_frame = tk.Frame(search_frame, bg='#0a0a1a')
        self.search_results_frame.pack(fill='both', expand=True, pady=20)

        results_label = tk.Label(self.search_results_frame, text="Search Results:",
                                 bg='#0a0a1a', fg='#ffffff', font=('Arial', 12, 'bold'))
        results_label.pack(anchor='w')

        self.search_text_area = scrolledtext.ScrolledText(self.search_results_frame, bg='#1a1a3a', fg='#ffffff',
                                                          font=('Consolas', 10), height=20)
        self.search_text_area.pack(fill='both', expand=True)

    def perform_search(self):
        if not self.search_collection_var.get():
            messagebox.showwarning("Warning", "Please select a collection!")
            return

        if not self.search_field.get():
            messagebox.showwarning("Warning", "Please enter a field name!")
            return

        try:
            collection = self.db[self.search_collection_var.get()]
            field = self.search_field.get()
            condition = self.search_condition.get()
            value = self.search_value.get()

            try:
                if '.' in value:
                    value = float(value)
                else:
                    value = int(value)
            except ValueError:
                pass  # Keep as string

            if condition == "regex":
                query = {field: {"$regex": value, "$options": "i"}}
            else:
                mongo_operators = {
                    "eq": "$eq",
                    "gt": "$gt",
                    "lt": "$lt",
                    "gte": "$gte",
                    "lte": "$lte",
                    "ne": "$ne"
                }
                query = {field: {mongo_operators[condition]: value}}

            results = list(collection.find(query))

            self.search_text_area.delete('1.0', tk.END)
            if results:
                self.search_text_area.insert(tk.END, f"Found {len(results)} document(s):\n\n")
                for i, doc in enumerate(results, 1):
                    self.search_text_area.insert(tk.END, f"--- Document {i} ---\n")
                    for key, val in doc.items():
                        self.search_text_area.insert(tk.END, f"{key}: {val}\n")
                    self.search_text_area.insert(tk.END, "\n")
            else:
                self.search_text_area.insert(tk.END, "No documents found matching your criteria.")

        except Exception as e:
            messagebox.showerror("Error", f"Search failed: {str(e)}")

    def show_db_stats(self):
        self.clear_content_frame()

        stats_frame = tk.Frame(self.content_frame, bg='#0a0a1a')
        stats_frame.pack(fill='both', expand=True, padx=20, pady=20)

        title = ttk.Label(stats_frame, text="📈 Database Statistics", style='Heading.TLabel')
        title.pack(pady=20)

        stats_text = scrolledtext.ScrolledText(stats_frame, bg='#1a1a3a', fg='#ffffff',
                                               font=('Consolas', 12), height=25)
        stats_text.pack(fill='both', expand=True)

        def load_stats():
            try:
                stats_text.insert(tk.END, "🚀 CosmoTrack Database Statistics\n")
                stats_text.insert(tk.END, "=" * 50 + "\n\n")

                for collection_name in self.collections.keys():
                    count = self.db[collection_name].count_documents({})
                    stats_text.insert(tk.END, f"📊 {collection_name}: {count} documents\n")

                stats_text.insert(tk.END, "\n" + "=" * 50 + "\n\n")

                stats_text.insert(tk.END, f"🗄️ Database Name: {self.db.name}\n")
                stats_text.insert(tk.END, f"🔗 Connection Status: Connected\n")
                stats_text.insert(tk.END, f"📅 Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

                stats_text.insert(tk.END, "\n📋 Quick Insights:\n")
                stats_text.insert(tk.END, "-" * 30 + "\n")

                in_space = self.db.Astronauts.count_documents({"currently_in_space": True})
                stats_text.insert(tk.END, f"🧑‍🚀 Astronauts currently in space: {in_space}\n")

                active_missions = self.db.Missions.count_documents({})
                stats_text.insert(tk.END, f"🚀 Total missions recorded: {active_missions}\n")

                agencies = self.db.Agencies.count_documents({})
                stats_text.insert(tk.END, f"🏢 Space agencies: {agencies}\n")

                planets = self.db.Planets.count_documents({})
                stats_text.insert(tk.END, f"🪐 Planets tracked: {planets}\n")

            except Exception as e:
                stats_text.insert(tk.END, f"Error loading statistics: {str(e)}")

        threading.Thread(target=load_stats, daemon=True).start()


def main():
    root = tk.Tk()
    app = CosmoTrackGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()