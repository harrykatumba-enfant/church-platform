import json
import os
import flet as ft

# --- COLOR PALETTE DEFINITIONS ---
COLOR_BLUE = "#1A237E"
COLOR_PURPLE = "#4A148C"
COLOR_GOLD = "#FFC107"
COLOR_GREEN = "#2ECC71"
COLOR_WHITE = "#FFFFFF"
COLOR_DARK_TEXT = "#212121"

# CREATING A DIRECTORY AND FILES USING JSON
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_DIR, exist_ok=True)

FILES = {
    "prayer": os.path.join(DATA_DIR, "form_prayer.json"),
    "membership": os.path.join(DATA_DIR, "form_membership.json"),
    "testimonies": os.path.join(DATA_DIR, "form_testimonies.json"),
    "volunteer": os.path.join(DATA_DIR, "form_volunteer.json"),
    "announcements": os.path.join(DATA_DIR, "form_announcements.json"),
}


def load_json(key):
    path = FILES.get(key)
    if not path or not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_json(key, record):
    path = FILES.get(key)
    data = load_json(key)
    data.append(record)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def delete_json_record(key, index):
    path = FILES.get(key)
    data = load_json(key)
    if 0 <= index < len(data):
        data.pop(index)
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True
    return False

def update_json_record(key, index, updated_record):
    path= FILES.get(key)
    data = load_json(key)
    if 0 <= index < len(data):
        data[index] = updated_record
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True
    return False

def main(page: ft.Page):
    page.title = "Miracles Church of God International"
    page.bgcolor = COLOR_WHITE
    page.padding = 0

    #useful for limited access
    is_minister = False

    #useful for switching btn tabs
    current_tab = 0

    #search box related variables
    search_query = ""


    # --- NOTIFICATION ---
    def notify(msg, bg_color=COLOR_GREEN, text_color=COLOR_WHITE):
        page.show_dialog(
            ft.SnackBar(
                ft.Text(msg, color=text_color, weight=ft.FontWeight.BOLD),
                bgcolor=bg_color,
            )
        )

    # --- LOGIN ---
    username_input = ft.TextField(label="Username", width=260, border_color=COLOR_PURPLE)
    password_input = ft.TextField(
        label="Password",
        password=True,
        can_reveal_password=True,
        width=260,
        border_color=COLOR_PURPLE,
    )

    def close_login(e=None):
        login_dialog.open = False
        page.update()

    def perform_login(e):
        nonlocal is_minister, search_query

        if username_input.value == "minister" and password_input.value == "grace2026":
            is_minister = True
            search_query = ""
            username_input.value = ""
            password_input.value = ""
            login_dialog.open = False
            notify("Logged in successfully as Minister!", COLOR_GREEN)
            rebuild_ui()
        else:
            notify("Invalid credentials!", COLOR_PURPLE)

    def perform_logout(e):
        nonlocal is_minister, current_tab, search_query
        is_minister = False
        search_query = ""
        if current_tab == 4:
            current_tab = 0
        notify("Logged out", COLOR_BLUE)
        rebuild_ui()

    login_dialog = ft.AlertDialog(
        title=ft.Text("Minister Login Portal", color=COLOR_BLUE, weight=ft.FontWeight.BOLD),
        content=ft.Column([username_input, password_input], tight=True),
        actions=[
            ft.TextButton("Cancel", on_click=close_login),
            ft.Button("Login", bgcolor=COLOR_GREEN, color=COLOR_WHITE, on_click=perform_login),
        ],
    )

    def open_login(e):
        login_dialog.open = True
        page.show_dialog(login_dialog)

    def submit_prayer(e):
        if not prayer_name.value or not prayer_country.value or not prayer_email.value or not prayer_req.value:
            notify("Please fill in the fields", COLOR_PURPLE)
            return
        save_json("prayer", {"name": prayer_name.value, "request": prayer_req.value})
        prayer_name.value = ""
        prayer_country.value = ""
        prayer_email.value = ""
        prayer_req.value = ""
        notify("Prayer request submitted successfully!", COLOR_GREEN)
        rebuild_ui()

    def submit_membership(e):
        if not mem_name.value or not mem_email.value or not mem_phone.value:
            notify("Please fill in the fields", COLOR_PURPLE)
            return
        save_json(
            "membership",
            {"name": mem_name.value, "email": mem_email.value, "phone": mem_phone.value},
        )
        mem_name.value = ""
        mem_email.value = ""
        mem_phone.value = ""
        notify("Membership application submitted!", COLOR_GREEN)
        rebuild_ui()

    def submit_testimony(e):
        if not test_name.value or not country_of_residence.value or not test_email.value or not testimonies.value:
            notify("Please fill in the details below and we will praise and thank God together")
            return
        save_json(
            "testimonies",
            {"name": test_name.value, "country": country_of_residence.value, "email": test_email.value, "testimonies": testimonies.value}
        )
        test_name.value=""
        country_of_residence.value=""
        test_email.value=""
        testimonies.value=""

        notify("Your testimony(testimonies) have been submitted")
        rebuild_ui()

    def submit_volunteer(e):
        if not vol_name.value:
            notify("Please provide your name", COLOR_PURPLE)
            return
        save_json("volunteer", {"name": vol_name.value, "department": vol_dept.value})
        vol_name.value = ""
        notify("Volunteer Registration submitted!", COLOR_GREEN)
        rebuild_ui()

    def submit_contact(e):
        if not contact_name.value or not contact_email.value or not contact_msg.value:
            notify("Please complete all contact fields.", COLOR_PURPLE)
            return

        contact_name.value = ""
        contact_email.value = ""
        contact_msg.value = ""
        notify("Message sent directly to the pastoral team!", COLOR_BLUE)

    def submit_announcement(e):
        if not anc_title.value or not anc_content.value:
            notify("Please fill in both the title and content!", COLOR_PURPLE)
            return

        save_json("announcements", {"title": anc_title.value, "content": anc_content.value})
        anc_title.value = ""
        anc_content.value = ""
        notify("Announcement posted successfully!", COLOR_GREEN)
        rebuild_ui()

    # --- FORM INPUT ---
    prayer_name = ft.TextField(label="Full Name", border_color=COLOR_BLUE)
    prayer_country = ft.TextField(label="Country of Residence", border_color=COLOR_BLUE)
    prayer_email = ft.TextField(label="Email Address", border_color=COLOR_BLUE)
    prayer_req = ft.TextField(
        label="Prayer Request",
        multiline=True,
        min_lines=3,
        max_lines=5,
        border_color=COLOR_BLUE,
    )

    mem_name = ft.TextField(label="Full Name", border_color=COLOR_BLUE)
    mem_email = ft.TextField(label="Email Address", border_color=COLOR_BLUE)
    mem_phone = ft.TextField(label="Phone Number", border_color=COLOR_BLUE)

    vol_name = ft.TextField(label="Full Name", border_color=COLOR_BLUE)
    vol_dept = ft.Dropdown(
        label="Department Choice",
        border_color=COLOR_BLUE,
        options=[
            ft.dropdown.Option("Ushering"),
            ft.dropdown.Option("Media & Tech"),
            ft.dropdown.Option("Worship Ministry"),
            ft.dropdown.Option("Children's Ministry"),
        ],
        value="Ushering",
    )

    contact_name = ft.TextField(label="Your Name", border_color=COLOR_PURPLE)
    contact_email = ft.TextField(label="Your Email", border_color=COLOR_PURPLE)
    contact_msg = ft.TextField(
        label="Your Message",
        multiline=True,
        min_lines=4,
        max_lines=6,
        border_color=COLOR_PURPLE,
    )

    test_name = ft.TextField(label="Name", border_color=COLOR_BLUE)
    country_of_residence = ft.TextField(label="Country of Residence", border_color=COLOR_BLUE)
    test_email = ft.TextField(label="Email Address", border_color=COLOR_BLUE)
    testimonies = ft.TextField(
        label="Your Testimonies",
        multiline=True,
        min_lines=4,
        max_lines=6,
        border_color=COLOR_PURPLE
    )

    anc_title = ft.TextField(label="Announcement Title", border_color=COLOR_GOLD)
    anc_content = ft.TextField(
        label="Details",
        multiline=True,
        min_lines=4,
        max_lines=6,
        border_color=COLOR_GOLD,
    )

    # --- PERSISTENT DASHBOARD CONTROLS (SO TYPING NEVER LOSES FOCUS) ---
    summary_text = ft.Text("", size=13, color=COLOR_DARK_TEXT)
    prayer_list_view = ft.ListView(spacing=10, padding=10)
    membership_list_view = ft.ListView(spacing=10, padding=10)
    testimonies_list_view = ft.ListView(spacing=10, padding=10)
    volunteer_list_view = ft.ListView(spacing=10, padding=10)
    prayer_tab = ft.Tab(label="Prayer Requests (0)")
    membership_tab = ft.Tab(label="Memberships (0)")
    testimony_tab = ft.Tab(label="Testimonies (0)")
    volunteer_tab = ft.Tab(label="Volunteers (0)")

    def open_edit_dialog(file_key:str, index:int, record: dict):
        #create a a textfield for every existing field in the JSON object (including any extra fields)
        field_inputs = {}
        for k, v in record.items():
            label_text = k.replace("_", "  ").title()
            is_long = len(str(v or"")) > 60
            field_inputs[k] = ft.TextField(
                label=label_text,
                value="" if v is None else str(v),
                multiline=is_long,
                max_lines=4 if is_long else 1,
                border_color=COLOR_BLUE,
                width=320
            )
    
            
        def close_edit(e=None):
            edit_dialog.open = False
            page.update()
        
    
        def save_changes(e):
            updated = {k:tf.value for k, tf in field_inputs.items()}
            if update_json_record(file_key, index, updated):
                edit_dialog.open = False
                notify("Record updated successfully!", COLOR_GREEN)
                rebuild_ui()
            else:
                notify("Could not update record.", COLOR_PURPLE)
    
        edit_dialog = ft.AlertDialog(
            title=ft.Text(f'Edit Record #{index +  1}', color=COLOR_BLUE, weight=ft.FontWeight.BOLD),
            content=ft.Column(list(field_inputs.values()), tight=True, scroll=ft.ScrollMode.AUTO),
            actions=[
                ft.TextButton("Cancel", on_click=close_edit),
                ft.Button("Save Changes", bgcolor=COLOR_GREEN, color=COLOR_WHITE, on_click=save_changes)
            ]
        )
    
        edit_dialog.open = True
        page.show_dialog(edit_dialog)
    
    def handle_delete_record(file_key: str, index:int):
            if delete_json_record(file_key, index):
                notify("Record deleted!", COLOR_PURPLE)
                rebuild_ui()
            else:
                notify("Could not delete record", COLOR_PURPLE)
            
    def format_record_card(title: str, record: dict, file_key: str, index:int):
        #automatically renders alll keys in 'record', including any extra fields you add
        field_controls = [
            ft.Text(
                f"{key.replace('_','_').title()}: {val if val not in (None, '') else 'N/A'}",
                size=14,
                color=COLOR_DARK_TEXT
            )
            for key, val in record.items()
        ]
    
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text(title, size=15, weight=ft.FontWeight.BOLD, color=COLOR_BLUE),
                    ft.Row([
                        ft.IconButton(
                            icon=ft.Icons.EDIT,
                            tooltip="Edit Record",
                            icon_color=COLOR_BLUE,
                            on_click=lambda e, k=file_key, i=index, r=record: open_edit_dialog(k, i, r)
                        ),
                        ft.IconButton(
                            icon=ft.Icons.DELETE,
                            tooltip="Delete record",
                            icon_color=COLOR_PURPLE,
                            on_click=lambda e, k=file_key, i=index: handle_delete_record(k, i)
                        )  
                    ], spacing=0)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                *field_controls
            ], spacing=4),
            bgcolor="#F9F9F9",
            border=ft.Border.all(1, COLOR_GOLD),
            border_radius=8,
            padding=12
        )
    
    def search_record(record: dict, query: str) -> bool:
        tokens = query.strip().lower().split()
        if not tokens:
            return True
    
        #Combine all fields in the record
        combine_text = " ".join(str(val or "").lower() for val in record.values())
    
        #every word must appear somewhere in the record  
        return all(token in combine_text for token in tokens)
    
    def on_search_change(e):
        nonlocal search_query
        search_query = e.control.value or ""
        rebuild_ui()

    search_box = ft.TextField(
        value="",
        label="Search by single letter, full name, email, or department",
        prefix_icon=ft.Icons.SEARCH,
        border_color=COLOR_PURPLE,
        focused_border_color=COLOR_BLUE,
        on_change=on_search_change,
        expand=True,
    )

    def refresh_dashboard_results():
        prayer_data = load_json("prayer")
        mem_data = load_json("membership")
        vol_data = load_json("volunteer")
        testimony_data = load_json("testimonies")
            
        filtered_prayers = [(idx, p) for idx, p in enumerate(prayer_data) if search_record(p, search_query)]
        filtered_members = [(idx, m) for idx, m in enumerate(mem_data) if search_record(m, search_query)]
        filtered_volunteers = [(idx, v) for idx, v in enumerate(vol_data) if search_record(v, search_query)]
        filtered_testimonies = [(idx, t) for idx, t in enumerate(testimony_data) if search_record(t, search_query)]

        empty_msg =(
                f"No matching records for '{search_query.strip()}'"
                if search_query.strip()
                else "No records found"
            )  

        prayer_list_view.controls = [
            format_record_card(
                title=f"Prayer Requests {idx + 1}",
                record=p,
                file_key="prayer",
                index=idx
            )
            for idx, p in filtered_prayers
        ] or [ft.Text(empty_msg, color=COLOR_DARK_TEXT)]

        membership_list_view.controls = [
            format_record_card(
                title=f"Membership Application {idx + 1}",
                record=m,
                file_key="membership",
                index=idx
            )
            for idx, m in filtered_members
        ] or [ft.Text(empty_msg, color=COLOR_DARK_TEXT)]

        testimonies_list_view.controls = [
            format_record_card(
                title=f"Testimonies {idx +1}",
                record=t,
                file_key="testimonies",
                index=idx
            )
            for idx, t in filtered_testimonies
        ] or [ft.Text(empty_msg, color=COLOR_DARK_TEXT)]

        volunteer_list_view.controls = [
            format_record_card(
                title=f"Volunteer Signup {idx + 1}",
                record=v,
                file_key="volunteer",
                index=idx
            )
            for idx, v in filtered_volunteers
        ] or [ft.Text(empty_msg, color=COLOR_DARK_TEXT)]

        prayer_tab.label = f"Prayer Requests ({len(filtered_prayers)})"
        membership_tab.label = f"Membership ({len(filtered_members)})"
        volunteer_tab.label =f"Volunteers ({len(filtered_volunteers)})"
        testimony_tab.label=f"Testimonies ({len(filtered_testimonies)})"

        total_matches = len(filtered_prayers)  + len(filtered_volunteers) + len(filtered_members) + len(filtered_testimonies)
        total_records = len(prayer_data) + len(mem_data) + len(vol_data) + len(testimony_data)
        summary_text.value = f"Showing {total_matches} of {total_records} total records"
            
        search_box.suffix_icon = (
            ft.IconButton(
                icon=ft.Icons.CLEAR,
                tooltip="Clear search",
                on_click=clear_search,
            )
            if search_query
            else None
        )    
    
    def clear_search(e):
        nonlocal search_query
        search_query = ""
        rebuild_ui()

    # --- VIEWS ---
    def dashboard_view():
        if not is_minister:
            return ft.Column([
                ft.Text("Access Restricted. Minister credentials required", color=COLOR_PURPLE, size=16)
            ])

        refresh_dashboard_results()
    
        dashboard_tabs = ft.Tabs(
            length=3,
            selected_index=0,
            content=ft.Column(
                [
                    ft.TabBar(
                        indicator_color=COLOR_GOLD,
                        label_color=COLOR_PURPLE,
                        unselected_label_color=COLOR_BLUE,
                        tabs=[
                            prayer_tab, membership_tab, testimony_tab, volunteer_tab
                        ],
                    ),
                    ft.TabBarView(
                        height=360,
                        controls=[
                           prayer_list_view,
                           membership_list_view,
                           testimonies_list_view,
                           volunteer_list_view
                        ],
                    ),
                ]
            ),
        )
    
        return ft.ListView(
            [
                ft.Text("Minister Data Dashboard", size=22, weight=ft.FontWeight.BOLD, color=COLOR_BLUE),
                ft.Row(
                    [search_box], alignment=ft.MainAxisAlignment.START
                ),
                summary_text,
                dashboard_tabs,
            ],
            expand=True,
            spacing=15,
        )
    

    def get_home_view():
        home_tabs = ft.Tabs(
            length=3,
            selected_index=0,
            width=700,
            content=ft.Column(
                [
                    ft.TabBar(
                        indicator_color=COLOR_GOLD,
                        label_color=COLOR_PURPLE,
                        unselected_label_color=COLOR_BLUE,
                        tabs=[
                            ft.Tab(label="Prayer Request"),
                            ft.Tab(label="Church Membership"),
                            ft.Tab(label="Testimonies"),
                            ft.Tab(label="Volunteer Signup"),
                        ],
                    ),
                    ft.TabBarView(
                        height=560,
                        controls=[
                            ft.Container(
                                content=ft.Column([
                                    prayer_name,
                                    prayer_country,
                                    prayer_email,
                                    prayer_req,
                                    ft.Button(
                                        "Submit Prayer Request",
                                        bgcolor=COLOR_GREEN,
                                        color=COLOR_WHITE,
                                        on_click=submit_prayer,
                                    ),
                                ]),
                                padding=15,
                            ),
                            ft.Container(
                                content=ft.Column([
                                    mem_name,
                                    mem_email,
                                    mem_phone,
                                    ft.Button(
                                        "Submit Application",
                                        bgcolor=COLOR_GREEN,
                                        color=COLOR_WHITE,
                                        on_click=submit_membership,
                                    ),
                                ]),
                                padding=15,
                            ),
                            ft.Container(
                                content=ft.Column([
                                    test_name,
                                    country_of_residence,
                                    test_email,
                                    testimonies,
                                    ft.Button(
                                        "Submit Testimony",
                                        bgcolor=COLOR_GREEN,
                                        color=COLOR_WHITE,
                                        on_click=submit_testimony,
                                    ),
                                ]),
                                padding=15
                            ),
                            ft.Container(
                                content=ft.Column([
                                    vol_name,
                                    vol_dept,
                                    ft.Button(
                                        "Sign Up to Serve",
                                        bgcolor=COLOR_GREEN,
                                        color=COLOR_WHITE,
                                        on_click=submit_volunteer,
                                    ),
                                ]),
                                padding=15,
                            ),
                        ],
                    ),
                ]
            ),
        )

        return ft.ListView(
            [
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                "Welcome to Miracles Church of God",
                                size=26,
                                weight=ft.FontWeight.BOLD,
                                color=COLOR_GOLD,
                            ),
                            ft.Text(
                                "Being Good, Doing Good",
                                size=16,
                                weight=ft.FontWeight.BOLD,
                                color=COLOR_WHITE,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    bgcolor=COLOR_BLUE,
                    padding=30,
                    border_radius=10,
                ),
                ft.Text("Upcoming Events", size=18, weight=ft.FontWeight.BOLD, color=COLOR_PURPLE),
                ft.Row([
                    ft.Container(
                        content=ft.Column([
                            ft.Image(
                                src="assets/anc.png",
                                height=120,
                                width=float("inf"),
                                fit=ft.BoxFit.COVER,
                                border_radius=6
                            ),
                            ft.Text("Sunday Worship", weight=ft.FontWeight.BOLD, color=COLOR_WHITE),
                            ft.Text("Every Sunday at 10:00 A.M.", color=COLOR_GOLD),
                        ]),
                        bgcolor=COLOR_PURPLE,
                        padding=15,
                        border_radius=8,
                        expand=True,
                    ),
                    ft.Container(
                        content=ft.Column([
                            ft.Image(
                                src="assets/anc.png",
                                height=120,
                                width=float("inf"),
                                fit=ft.BoxFit.COVER,
                                border_radius=6
                            ),
                            ft.Text("Midweek Bible Study", weight=ft.FontWeight.BOLD, color=COLOR_WHITE),
                            ft.Text("Wednesdays at 7:00 P.M.", color=COLOR_GOLD),
                        ]),
                        bgcolor=COLOR_BLUE,
                        padding=15,
                        border_radius=8,
                        expand=True,
                    ),
                ]),
                ft.Divider(color=COLOR_GOLD, height=2),
                ft.Text("Important Information", size=20, weight=ft.FontWeight.BOLD, color=COLOR_PURPLE),
                ft.Container(
                    content=ft.Text(
                        "Online streaming is active on all our social platforms", color=COLOR_DARK_TEXT
                    ),
                    border=ft.Border.all(2, COLOR_GOLD),
                    padding=12,
                    border_radius=6,
                ),
                ft.Divider(color=COLOR_GOLD, height=2),
                ft.Text("Get Connected", size=20, weight=ft.FontWeight.BOLD, color=COLOR_BLUE),
                home_tabs,
            ],
            expand=True,
            spacing=15,
        )

    def get_about_view():
        return ft.ListView(
            [
                ft.Container(
                    content=ft.Column([
                        ft.Text("About Miracles Church of God International (MCOG)", size=22, weight=ft.FontWeight.BOLD, color=COLOR_WHITE),
                        ft.Text("Slogan: Being Good, Doing Good", color=COLOR_GOLD),
                    ]),
                    bgcolor=COLOR_PURPLE,
                    padding=20,
                    border_radius=8,
                ),
                ft.Text("Pastoral Leadership", size=18, weight=ft.FontWeight.BOLD, color=COLOR_BLUE),
                ft.Row(
                    [
                        ft.Column([
                            ft.Icon(ft.Icons.ACCOUNT_CIRCLE, size=60, color=COLOR_GOLD),
                            ft.Text("Senior Pastor", color=COLOR_DARK_TEXT),
                        ]),
                        ft.Column([
                            ft.Icon(ft.Icons.ACCOUNT_CIRCLE, size=60, color=COLOR_GOLD),
                            ft.Text("Associate Pastor", color=COLOR_DARK_TEXT),
                        ]),
                    ],
                    spacing=40,
                ),
                ft.Divider(color=COLOR_GOLD, height=2),
                ft.Text("Location & Hours", size=18, weight=ft.FontWeight.BOLD, color=COLOR_BLUE),
                ft.Text("123 Faith Avenue | Mon - Fri: 9:00 A.M. - 4:00 P.M.", color=COLOR_DARK_TEXT),
            ],
            expand=True,
            spacing=15,
        )

    def get_contact_view():
        return ft.ListView(
            [
                ft.Text("Contact Pastoral Team", size=22, weight=ft.FontWeight.BOLD, color=COLOR_PURPLE),
                contact_name,
                contact_email,
                contact_msg,
                ft.Button("Send Message", bgcolor=COLOR_GREEN, color=COLOR_WHITE, on_click=submit_contact),
            ],
            expand=True,
            spacing=15,
        )

    def get_announcement_view():
        controls = [ft.Text("Church Announcements", size=22, weight=ft.FontWeight.BOLD, color=COLOR_BLUE)]

        if is_minister:
            controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Text("Publish New Announcement", weight=ft.FontWeight.BOLD, color=COLOR_BLUE),
                        anc_title,
                        anc_content,
                        ft.Button(
                            "Publish Announcement",
                            bgcolor=COLOR_GREEN,
                            color=COLOR_WHITE,
                            on_click=submit_announcement,
                        ),
                    ]),
                    border=ft.Border.all(2, COLOR_GOLD),
                    padding=15,
                    border_radius=8,
                )
            )

        items = load_json("announcements")
        if not items:
            controls.append(ft.Text("No announcements posted yet", color=COLOR_DARK_TEXT))
        else:
            for item in reversed(items):
                controls.append(
                    ft.Container(
                        content=ft.Column([
                            ft.Text(
                                item.get("title", "Untitled"),
                                size=16,
                                weight=ft.FontWeight.BOLD,
                                color=COLOR_WHITE,
                            ),
                            ft.Text(item.get("content", ""), color=COLOR_GOLD),
                        ]),
                        bgcolor=COLOR_PURPLE,
                        padding=15,
                        border_radius=8,
                    )
                )
        return ft.ListView(controls, expand=True, spacing=15)


    # --- NAVIGATION BAR & ROUTING ---
    def navigate(e):
        nonlocal current_tab
        current_tab = e.control.selected_index
        rebuild_ui()

    def rebuild_ui():
        page.controls.clear()

        dest_specs = [
            (ft.Icons.HOME, ft.Icons.HOME, "Home"),
            (ft.Icons.INFO, ft.Icons.INFO, "About"),
            (ft.Icons.EMAIL, ft.Icons.EMAIL, "Contact Us"),
            (ft.Icons.CAMPAIGN, ft.Icons.CAMPAIGN, "Announcements")
        ]
        if is_minister:
            dest_specs.append((ft.Icons.DASHBOARD, ft.Icons.DASHBOARD, "Dashboard"))

        active_idx = current_tab if 0 <= current_tab < len(dest_specs) else 0

        nav_items = [
            ft.NavigationRailDestination(
                icon=ft.Icon(
                    icon_data,
                    color=COLOR_PURPLE if idx == active_idx else COLOR_BLUE
                ),
                selected_icon=ft.Icon(
                    selected_icon_data,
                    color=COLOR_DARK_TEXT,
                ),
                label=label
            )
            for idx, (icon_data, selected_icon_data, label) in enumerate(dest_specs)
        ]

        rail = ft.NavigationRail(
            selected_index=current_tab if current_tab < len(nav_items) else 0,
            label_type=ft.NavigationRailLabelType.ALL,
            destinations=nav_items,
            on_change=navigate,
            bgcolor=COLOR_WHITE,
            indicator_color=COLOR_GOLD,
            use_indicator=True,
            indicator_shape=ft.RoundedRectangleBorder(radius=12),
            selected_label_text_style=ft.TextStyle(
                color=COLOR_DARK_TEXT,
                weight=ft.FontWeight.BOLD,
                size=15
            ),
            unselected_label_text_style=ft.TextStyle(
                color=COLOR_DARK_TEXT,
                weight=ft.FontWeight.NORMAL,
                size=14
            )
        )

        views = [get_home_view(), get_about_view(), get_contact_view(), get_announcement_view()]
        if is_minister:
            views.append(dashboard_view())

        active_content = views[active_idx]

        action_button = (
            ft.Button("Logout Minister", on_click=perform_logout)
            if is_minister
            else ft.Button(
                "Minister Login",        
                bgcolor=COLOR_GOLD,
                color=COLOR_DARK_TEXT,
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=8),
                    padding=8,
                ),
                on_click=open_login,
            )
        )

        app_bar = ft.Container(
            content=ft.Row(
                [
                    ft.Row([
                        ft.Icon(ft.Icons.CHURCH, size=30, color=ft.Colors.WHITE),
                        ft.Text(
                            "Miracles Church of God",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.WHITE,
                        ),
                    ]),
                    action_button,
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            bgcolor=ft.Colors.BLUE_800,
            padding=15,
        )

        page.add(
            app_bar,
            ft.Row(
                [rail, ft.VerticalDivider(width=1), ft.Container(content=active_content, expand=True, padding=20)],
                expand=True,
            ),
        )

    rebuild_ui()


# Launch in browser mode or desktop mode
ft.run(main, view=ft.AppView.WEB_BROWSER)