
import os
import sqlite3
import secrets

from functools import wraps
from datetime import datetime

from flask import (
    Flask, render_template, request, redirect,
    url_for, session, flash, g, abort
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


# ==========================================
# 1. FLASK CONFIGURATION
# ==========================================

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "dev-only-change-this-secret"
)

app.config["DATABASE"] = os.path.join(
    app.root_path,
    "helpdesk.db"
)


# ==========================================
# 2. CONSTANTS
# ==========================================

STATUSES = [
    "Open",
    "In Progress",
    "Resolved"
]

PRIORITIES = [
    "Low",
    "Medium",
    "High",
    "Critical"
]

CATEGORIES = [
    "Hardware",
    "Software",
    "Network",
    "Email",
    "Printer",
    "Login / Access",
    "Other"
]

ASSET_STATUSES = [
    "Available",
    "Assigned",
    "Under Maintenance"
]


def current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


# ==========================================
# 3. DATABASE CONNECTION
# ==========================================

def get_db():

    if "db" not in g:

        g.db = sqlite3.connect(
            app.config["DATABASE"]
        )

        g.db.row_factory = sqlite3.Row

        g.db.execute("PRAGMA foreign_keys = ON")

    return g.db


@app.teardown_appcontext
def close_db(error=None):

    db = g.pop("db", None)

    if db is not None:
        db.close()


# ==========================================
# 4. DATABASE INITIALIZATION
# ==========================================

def init_db():

    db = get_db()

    db.executescript("""

        CREATE TABLE IF NOT EXISTS users (

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'employee',
            created_at TEXT NOT NULL

        );


        CREATE TABLE IF NOT EXISTS tickets (

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Open',
            user_id INTEGER NOT NULL,
            assigned_to TEXT DEFAULT '',
            created_at TEXT NOT NULL,

            FOREIGN KEY(user_id)
                REFERENCES users(id)

        );


        CREATE TABLE IF NOT EXISTS assets (

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            asset_name TEXT NOT NULL,
            asset_type TEXT NOT NULL,
            serial_number TEXT UNIQUE NOT NULL,
            assigned_to TEXT DEFAULT '',
            asset_status TEXT NOT NULL DEFAULT 'Available',
            created_at TEXT NOT NULL

        );


        CREATE TABLE IF NOT EXISTS app_settings (

            setting_key TEXT PRIMARY KEY,
            setting_value TEXT NOT NULL

        );

    """)


    # --------------------------------------
    # DEFAULT ADMIN ACCOUNT
    # --------------------------------------

    admin = db.execute("""
        SELECT id
        FROM users
        WHERE email = ?
    """, ("admin@helpdesk.local",)).fetchone()


    if not admin:

        db.execute("""

            INSERT INTO users
            (name, email, password, role, created_at)

            VALUES (?, ?, ?, ?, ?)

        """, (
            "Helpdesk Admin",
            "admin@helpdesk.local",
            generate_password_hash("Admin@123"),
            "admin",
            current_time()
        ))


    # --------------------------------------
    # DEMO ASSETS - INSERT ONLY ONCE
    # --------------------------------------

    demo_seeded = db.execute("""
        SELECT setting_value
        FROM app_settings
        WHERE setting_key = 'demo_assets_seeded'
    """).fetchone()


    if not demo_seeded:

        demo_assets = [

            (
                "Dell Latitude Laptop",
                "Laptop",
                "DELL-LAP-001",
                "Aakash Nath",
                "Assigned",
                current_time()
            ),

            (
                "HP ProDesk Desktop",
                "Desktop",
                "HP-DES-002",
                "Rahul Das",
                "Assigned",
                current_time()
            ),

            (
                "Samsung Monitor",
                "Monitor",
                "SAM-MON-003",
                "Priya Sharma",
                "Assigned",
                current_time()
            ),

            (
                "HP LaserJet Printer",
                "Printer",
                "HP-PRN-004",
                "Amit Roy",
                "Assigned",
                current_time()
            ),

            (
                "Logitech Keyboard",
                "Keyboard",
                "LOG-KEY-005",
                "Aakash Nath",
                "Assigned",
                current_time()
            ),

            (
                "Dell Wireless Mouse",
                "Mouse",
                "DELL-MOU-006",
                "Rahul Das",
                "Assigned",
                current_time()
            ),

            (
                "Lenovo ThinkPad Laptop",
                "Laptop",
                "LEN-LAP-007",
                "Priya Sharma",
                "Under Maintenance",
                current_time()
            ),

            (
                "LG Monitor",
                "Monitor",
                "LG-MON-008",
                "Rahul Das",
                "Assigned",
                current_time()
            ),

            (
                "Canon Printer",
                "Printer",
                "CAN-PRN-009",
                "Amit Roy",
                "Assigned",
                current_time()
            ),

            (
                "HP Desktop Computer",
                "Desktop",
                "HP-DES-010",
                "Suman Das",
                "Assigned",
                current_time()
            )

        ]


        db.executemany("""

            INSERT OR IGNORE INTO assets

            (
                asset_name,
                asset_type,
                serial_number,
                assigned_to,
                asset_status,
                created_at
            )

            VALUES (?, ?, ?, ?, ?, ?)

        """, demo_assets)


        db.execute("""

            INSERT INTO app_settings
            (setting_key, setting_value)

            VALUES ('demo_assets_seeded', 'yes')

        """)


    # --------------------------------------
    # DEMO EMPLOYEES AND TICKETS - ONCE ONLY
    # --------------------------------------

    demo_tickets_seeded = db.execute("""
        SELECT setting_value
        FROM app_settings
        WHERE setting_key = 'demo_tickets_seeded'
    """).fetchone()


    if not demo_tickets_seeded:

        demo_employees = [

            (
                "Aakash Nath",
                "aakash.nath.demo@helpdesk.local"
            ),

            (
                "Rahul Das",
                "rahul.das.demo@helpdesk.local"
            ),

            (
                "Priya Sharma",
                "priya.sharma.demo@helpdesk.local"
            ),

            (
                "Amit Roy",
                "amit.roy.demo@helpdesk.local"
            ),

            (
                "Suman Das",
                "suman.das.demo@helpdesk.local"
            )

        ]


        employee_ids = {}


        # Create demo employee accounts.
        # Existing accounts with these emails are reused.

        for employee_name, employee_email in demo_employees:

            existing_user = db.execute("""
                SELECT id
                FROM users
                WHERE email = ?
            """, (employee_email,)).fetchone()


            if existing_user:

                employee_ids[employee_name] = existing_user["id"]

            else:

                temporary_password = secrets.token_urlsafe(24)

                cursor = db.execute("""

                    INSERT INTO users

                    (
                        name,
                        email,
                        password,
                        role,
                        created_at
                    )

                    VALUES (?, ?, ?, 'employee', ?)

                """, (
                    employee_name,
                    employee_email,
                    generate_password_hash(temporary_password),
                    current_time()
                ))

                employee_ids[employee_name] = cursor.lastrowid


        # Ten realistic demo support tickets.
        # Two tickets for each demo employee.

        demo_tickets = [

            (
                "Aakash Nath",
                "Laptop Not Connecting to Wi-Fi",
                "The office laptop is unable to connect to the office Wi-Fi network. Other devices are working normally.",
                "Network",
                "High",
                "Open",
                "IT Support"
            ),

            (
                "Aakash Nath",
                "Keyboard Keys Not Responding",
                "Some keys on the assigned keyboard are not responding properly while typing.",
                "Hardware",
                "Medium",
                "Resolved",
                "IT Support"
            ),

            (
                "Rahul Das",
                "Outlook Not Syncing Emails",
                "Microsoft Outlook is not synchronizing new emails. The inbox is showing old messages only.",
                "Email",
                "Medium",
                "In Progress",
                "IT Support"
            ),

            (
                "Rahul Das",
                "Desktop Running Very Slowly",
                "The office desktop takes a long time to start and applications are responding slowly.",
                "Hardware",
                "High",
                "Open",
                "IT Support"
            ),

            (
                "Priya Sharma",
                "Printer Not Responding",
                "The assigned office printer is not responding to print commands from the workstation.",
                "Printer",
                "Medium",
                "Resolved",
                "IT Support"
            ),

            (
                "Priya Sharma",
                "Unable to Access Shared Folder",
                "The employee is receiving an access denied message while opening the shared office folder.",
                "Login / Access",
                "High",
                "In Progress",
                "IT Support"
            ),

            (
                "Amit Roy",
                "Software Installation Required",
                "Requesting installation of the required office software on the assigned desktop computer.",
                "Software",
                "Low",
                "Open",
                "IT Support"
            ),

            (
                "Amit Roy",
                "Monitor Display Flickering",
                "The office monitor display flickers intermittently during normal usage.",
                "Hardware",
                "Medium",
                "Resolved",
                "IT Support"
            ),

            (
                "Suman Das",
                "Password Reset Required",
                "Unable to log in to the office system. Requesting assistance with password reset.",
                "Login / Access",
                "High",
                "Open",
                "IT Support"
            ),

            (
                "Suman Das",
                "Internet Connection Intermittent",
                "The internet connection disconnects frequently while accessing office applications.",
                "Network",
                "Critical",
                "In Progress",
                "IT Support"
            )

        ]


        for ticket in demo_tickets:

            employee_name = ticket[0]

            db.execute("""

                INSERT INTO tickets

                (
                    title,
                    description,
                    category,
                    priority,
                    status,
                    user_id,
                    assigned_to,
                    created_at
                )

                VALUES (?, ?, ?, ?, ?, ?, ?, ?)

            """, (
                ticket[1],
                ticket[2],
                ticket[3],
                ticket[4],
                ticket[5],
                employee_ids[employee_name],
                ticket[6],
                current_time()
            ))


        db.execute("""

            INSERT INTO app_settings
            (setting_key, setting_value)

            VALUES ('demo_tickets_seeded', 'yes')

        """)


    db.commit()


@app.before_request
def prepare_database():

    init_db()


# ==========================================
# 5. LOGIN AND ADMIN DECORATORS
# ==========================================

def login_required(view):

    @wraps(view)
    def wrapped(*args, **kwargs):

        if "user_id" not in session:

            flash(
                "Please log in first.",
                "warning"
            )

            return redirect(url_for("login"))

        return view(*args, **kwargs)

    return wrapped


def admin_required(view):

    @wraps(view)
    @login_required
    def wrapped(*args, **kwargs):

        if session.get("role") != "admin":

            abort(403)

        return view(*args, **kwargs)

    return wrapped


# ==========================================
# 6. HOME PAGE
# ==========================================

@app.route("/")
def index():

    if "user_id" in session:

        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


# ==========================================
# 7. USER REGISTRATION
# ==========================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get(
            "name", ""
        ).strip()

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )


        if not name or not email or len(password) < 8:

            flash(
                "Enter all details. Password must be at least 8 characters.",
                "danger"
            )

            return redirect(url_for("register"))


        db = get_db()

        try:

            db.execute("""

                INSERT INTO users

                (
                    name,
                    email,
                    password,
                    role,
                    created_at
                )

                VALUES (?, ?, ?, 'employee', ?)

            """, (
                name,
                email,
                generate_password_hash(password),
                current_time()
            ))

            db.commit()

            flash(
                "Account created successfully. Please log in.",
                "success"
            )

            return redirect(url_for("login"))


        except sqlite3.IntegrityError:

            flash(
                "This email is already registered.",
                "danger"
            )


    return render_template("register.html")


# ==========================================
# 8. USER LOGIN
# ==========================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )


        user = get_db().execute("""

            SELECT *
            FROM users
            WHERE email = ?

        """, (email,)).fetchone()


        if user and check_password_hash(
            user["password"],
            password
        ):

            session.clear()

            session["user_id"] = user["id"]

            session["name"] = user["name"]

            session["role"] = user["role"]

            return redirect(url_for("dashboard"))


        flash(
            "Incorrect email or password.",
            "danger"
        )


    return render_template("login.html")


# ==========================================
# 9. LOGOUT
# ==========================================

@app.route("/logout")
@login_required
def logout():

    session.clear()

    flash(
        "You have logged out successfully.",
        "success"
    )

    return redirect(url_for("login"))


# ==========================================
# 10. DASHBOARD
# ==========================================

@app.route("/dashboard")
@login_required
def dashboard():

    db = get_db()

    is_admin = session.get("role") == "admin"


    if is_admin:

        tickets = db.execute("""

            SELECT tickets.*,
                   users.name AS employee_name

            FROM tickets

            JOIN users
                ON tickets.user_id = users.id

            ORDER BY tickets.id DESC

            LIMIT 5

        """).fetchall()


        total = db.execute(
            "SELECT COUNT(*) FROM tickets"
        ).fetchone()[0]


        opened = db.execute("""
            SELECT COUNT(*)
            FROM tickets
            WHERE status = 'Open'
        """).fetchone()[0]


        progress = db.execute("""
            SELECT COUNT(*)
            FROM tickets
            WHERE status = 'In Progress'
        """).fetchone()[0]


        resolved = db.execute("""
            SELECT COUNT(*)
            FROM tickets
            WHERE status = 'Resolved'
        """).fetchone()[0]


    else:

        user_id = session["user_id"]

        tickets = db.execute("""

            SELECT tickets.*,
                   users.name AS employee_name

            FROM tickets

            JOIN users
                ON tickets.user_id = users.id

            WHERE tickets.user_id = ?

            ORDER BY tickets.id DESC

            LIMIT 5

        """, (user_id,)).fetchall()


        total = db.execute("""
            SELECT COUNT(*)
            FROM tickets
            WHERE user_id = ?
        """, (user_id,)).fetchone()[0]


        opened = db.execute("""
            SELECT COUNT(*)
            FROM tickets
            WHERE user_id = ?
            AND status = 'Open'
        """, (user_id,)).fetchone()[0]


        progress = db.execute("""
            SELECT COUNT(*)
            FROM tickets
            WHERE user_id = ?
            AND status = 'In Progress'
        """, (user_id,)).fetchone()[0]


        resolved = db.execute("""
            SELECT COUNT(*)
            FROM tickets
            WHERE user_id = ?
            AND status = 'Resolved'
        """, (user_id,)).fetchone()[0]


    asset_count = 0

    if is_admin:

        asset_count = db.execute("""
            SELECT COUNT(*)
            FROM assets
        """).fetchone()[0]


    return render_template(
        "dashboard.html",
        tickets=tickets,
        total=total,
        opened=opened,
        progress=progress,
        resolved=resolved,
        asset_count=asset_count,
        is_admin=is_admin
    )


# ==========================================
# 11. VIEW SUPPORT TICKETS
# ==========================================

@app.route("/tickets")
@login_required
def tickets():

    db = get_db()


    if session.get("role") == "admin":

        rows = db.execute("""

            SELECT

                tickets.*,

                users.id AS employee_id,
                users.name AS employee_name,
                users.email AS employee_email,
                users.role AS employee_role,
                users.created_at AS employee_created_at,


                (
                    SELECT COUNT(*)
                    FROM tickets t
                    WHERE t.user_id = users.id
                ) AS total_tickets,


                (
                    SELECT COUNT(*)
                    FROM tickets t
                    WHERE t.user_id = users.id
                    AND t.status = 'Open'
                ) AS open_tickets,


                (
                    SELECT COUNT(*)
                    FROM tickets t
                    WHERE t.user_id = users.id
                    AND t.status = 'In Progress'
                ) AS progress_tickets,


                (
                    SELECT COUNT(*)
                    FROM tickets t
                    WHERE t.user_id = users.id
                    AND t.status = 'Resolved'
                ) AS resolved_tickets


            FROM tickets

            JOIN users
                ON tickets.user_id = users.id

            ORDER BY tickets.id DESC

        """).fetchall()


    else:

        rows = db.execute("""

            SELECT
                tickets.*,
                users.name AS employee_name

            FROM tickets

            JOIN users
                ON tickets.user_id = users.id

            WHERE tickets.user_id = ?

            ORDER BY tickets.id DESC

        """, (session["user_id"],)).fetchall()


    return render_template(
        "tickets.html",
        tickets=rows
    )


# ==========================================
# 12. CREATE NEW SUPPORT TICKET
# ==========================================

@app.route("/tickets/new", methods=["GET", "POST"])
@login_required
def new_ticket():

    if request.method == "POST":

        title = request.form.get(
            "title", ""
        ).strip()

        description = request.form.get(
            "description", ""
        ).strip()

        category = request.form.get(
            "category", ""
        )

        priority = request.form.get(
            "priority", ""
        )


        if (
            not title
            or not description
            or len(title) > 120
            or len(description) > 3000
            or category not in CATEGORIES
            or priority not in PRIORITIES
        ):

            flash(
                "Please complete all fields correctly.",
                "danger"
            )

            return redirect(url_for("new_ticket"))


        db = get_db()

        db.execute("""

            INSERT INTO tickets

            (
                title,
                description,
                category,
                priority,
                status,
                user_id,
                created_at
            )

            VALUES (?, ?, ?, ?, 'Open', ?, ?)

        """, (
            title,
            description,
            category,
            priority,
            session["user_id"],
            current_time()
        ))

        db.commit()

        flash(
            "Your support ticket has been submitted successfully.",
            "success"
        )

        return redirect(url_for("tickets"))


    return render_template(
        "ticket_form.html",
        categories=CATEGORIES,
        priorities=PRIORITIES
    )


# ==========================================
# 13. ADMIN UPDATE TICKET
# ==========================================

@app.route(
    "/tickets/<int:ticket_id>/update",
    methods=["POST"]
)
@admin_required
def update_ticket(ticket_id):

    status = request.form.get(
        "status", ""
    )

    assigned_to = request.form.get(
        "assigned_to", ""
    ).strip()


    if status not in STATUSES:

        abort(400)


    db = get_db()

    ticket = db.execute("""
        SELECT id
        FROM tickets
        WHERE id = ?
    """, (ticket_id,)).fetchone()


    if not ticket:

        abort(404)


    db.execute("""

        UPDATE tickets

        SET status = ?,
            assigned_to = ?

        WHERE id = ?

    """, (
        status,
        assigned_to,
        ticket_id
    ))

    db.commit()

    flash(
        "Ticket updated successfully.",
        "success"
    )

    return redirect(url_for("tickets"))


# ==========================================
# 14. IT ASSET MANAGEMENT
# ==========================================

@app.route("/assets", methods=["GET", "POST"])
@admin_required
def assets():

    db = get_db()


    if request.method == "POST":

        name = request.form.get(
            "asset_name", ""
        ).strip()

        asset_type = request.form.get(
            "asset_type", ""
        ).strip()

        serial = request.form.get(
            "serial_number", ""
        ).strip()

        assigned = request.form.get(
            "assigned_to", ""
        ).strip()

        status = request.form.get(
            "asset_status", "Available"
        )


        if (
            not name
            or not asset_type
            or not serial
            or status not in ASSET_STATUSES
        ):

            flash(
                "Please enter valid asset details.",
                "danger"
            )

            return redirect(url_for("assets"))


        try:

            db.execute("""

                INSERT INTO assets

                (
                    asset_name,
                    asset_type,
                    serial_number,
                    assigned_to,
                    asset_status,
                    created_at
                )

                VALUES (?, ?, ?, ?, ?, ?)

            """, (
                name,
                asset_type,
                serial,
                assigned,
                status,
                current_time()
            ))

            db.commit()

            flash(
                "Asset added successfully.",
                "success"
            )


        except sqlite3.IntegrityError:

            flash(
                "This serial number already exists.",
                "danger"
            )


        return redirect(url_for("assets"))


    rows = db.execute("""

        SELECT *
        FROM assets
        ORDER BY id DESC

    """).fetchall()


    return render_template(
        "assets.html",
        assets=rows
    )


# ==========================================
# 15. DELETE ASSET
# ==========================================

@app.route(
    "/assets/<int:asset_id>/delete",
    methods=["POST"]
)
@admin_required
def delete_asset(asset_id):

    db = get_db()

    asset = db.execute("""
        SELECT id
        FROM assets
        WHERE id = ?
    """, (asset_id,)).fetchone()


    if not asset:

        abort(404)


    db.execute("""
        DELETE FROM assets
        WHERE id = ?
    """, (asset_id,))

    db.commit()

    flash(
        "Asset deleted successfully.",
        "success"
    )

    return redirect(url_for("assets"))


# ==========================================
# 16. ERROR HANDLERS
# ==========================================

@app.errorhandler(403)
def forbidden(error):

    return (
        "403 - You do not have permission to access this page.",
        403
    )


@app.errorhandler(404)
def not_found(error):

    return (
        "404 - Page not found.",
        404
    )


# ==========================================
# 17. RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )
