import wx
import wx.grid
import wx.adv
import mysql.connector
from datetime import datetime
import os
import sys
from datetime import datetime, timedelta

# Custom color scheme
COLORS = {
    "primary": "#1a73e8",      # Blue
    "secondary": "#e8f0fe",    # Light blue
    "accent": "#34a853",       # Green
    "warning": "#fbbc04",      # Yellow
    "danger": "#ea4335",       # Red
    "light": "#ffffff",        # Whi
    "dark": "#202124",         # Near black
    "gray": "#dadce0"          # Light gray
}

class LoginPanel(wx.Panel):
    def __init__(self, parent, frame):
        wx.Panel.__init__(self, parent)
        self.parent = parent
        self.frame = frame  # Store reference to the main frame
        self.SetBackgroundColour(COLORS["light"])
        
        # Create a main vertical box sizer
        main_sizer = wx.BoxSizer(wx.VERTICAL)
        
        # Add logo/banner
        logo_font = wx.Font(24, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        logo_text = wx.StaticText(self, label="LIBRARY MANAGEMENT SYSTEM")
        logo_text.SetFont(logo_font)
        logo_text.SetForegroundColour(COLORS["primary"])
        
        # Center the logo
        logo_sizer = wx.BoxSizer(wx.HORIZONTAL)
        logo_sizer.Add((0, 0), 1, wx.EXPAND)
        logo_sizer.Add(logo_text, 0, wx.ALL, 20)
        logo_sizer.Add((0, 0), 1, wx.EXPAND)
        
        main_sizer.Add(logo_sizer, 0, wx.EXPAND | wx.TOP, 40)
        
        # Add login form in a styled panel
        login_panel = wx.Panel(self)
        login_panel.SetBackgroundColour(COLORS["secondary"])
        
        login_sizer = wx.BoxSizer(wx.VERTICAL)
        login_title = wx.StaticText(login_panel, label="Login")
        login_title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        login_title.SetForegroundColour(COLORS["dark"])
        
        login_sizer.Add(login_title, 0, wx.ALL, 10)
        
        # Username field
        username_label = wx.StaticText(login_panel, label="Username:")
        self.username_ctrl = wx.TextCtrl(login_panel, size=(280, -1))
        
        username_sizer = wx.BoxSizer(wx.HORIZONTAL)
        username_sizer.Add(username_label, 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 10)
        username_sizer.Add(self.username_ctrl, 1, wx.EXPAND)
        
        login_sizer.Add(username_sizer, 0, wx.EXPAND | wx.ALL, 10)
        
        # Password field
        password_label = wx.StaticText(login_panel, label="Password:")
        self.password_ctrl = wx.TextCtrl(login_panel, style=wx.TE_PASSWORD, size=(280, -1))
        
        password_sizer = wx.BoxSizer(wx.HORIZONTAL)
        password_sizer.Add(password_label, 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 10)
        password_sizer.Add(self.password_ctrl, 1, wx.EXPAND)
        
        login_sizer.Add(password_sizer, 0, wx.EXPAND | wx.ALL, 10)
        
        # Login button
        self.login_btn = wx.Button(login_panel, label="Login", size=(100, 35))
        self.login_btn.SetBackgroundColour(COLORS["primary"])
        self.login_btn.SetForegroundColour(COLORS["light"])
        
        # Bind login button event
        self.login_btn.Bind(wx.EVT_BUTTON, self.on_login)
        
        # Center the login button
        btn_sizer = wx.BoxSizer(wx.HORIZONTAL)
        btn_sizer.Add((0, 0), 1, wx.EXPAND)
        btn_sizer.Add(self.login_btn, 0, wx.ALL, 10)
        btn_sizer.Add((0, 0), 1, wx.EXPAND)
        
        login_sizer.Add(btn_sizer, 0, wx.EXPAND | wx.BOTTOM, 10)
        
        # Status message
        self.status_text = wx.StaticText(login_panel, label="")
        self.status_text.SetForegroundColour(COLORS["danger"])
        login_sizer.Add(self.status_text, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        
        login_panel.SetSizer(login_sizer)
        
        # Center the login panel
        panel_sizer = wx.BoxSizer(wx.HORIZONTAL)
        panel_sizer.Add((0, 0), 1, wx.EXPAND)
        panel_sizer.Add(login_panel, 0, wx.ALL | wx.EXPAND, 20)
        panel_sizer.Add((0, 0), 1, wx.EXPAND)
        
        main_sizer.Add(panel_sizer, 0, wx.EXPAND)
        main_sizer.Add((0, 40))  # Add space at the bottom
        
        self.SetSizerAndFit(main_sizer)
    
    def on_login(self, event):
        username = self.username_ctrl.GetValue()
        password = self.password_ctrl.GetValue()
        
        if not username or not password:
            self.status_text.SetLabel("Please enter both username and password")
            return
        
        # Use frame instead of parent to access library_system
        if self.frame.library_system.authenticate(username, password):
            self.frame.show_dashboard()
        else:
            self.status_text.SetLabel("Invalid username or password")


class DashboardPanel(wx.Panel):
    def __init__(self, parent, frame):
        wx.Panel.__init__(self, parent)
        self.parent = parent
        self.frame = frame  # Store reference to the main frame
        self.SetBackgroundColour(COLORS["light"])
        
        # Create main sizer
        main_sizer = wx.BoxSizer(wx.VERTICAL)
        
        # Header with user info and logout button
        header_panel = wx.Panel(self)
        header_panel.SetBackgroundColour(COLORS["primary"])
        
        header_sizer = wx.BoxSizer(wx.HORIZONTAL)
        
        # Title
        title = wx.StaticText(header_panel, label="LIBRARY MANAGEMENT SYSTEM")
        title.SetForegroundColour(COLORS["light"])
        title.SetFont(wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        
        # User info
        user_name = self.frame.library_system.current_user["full_name"] if self.frame.library_system.current_user else "Admin"
        user_info = wx.StaticText(header_panel, label=f"Welcome, {user_name}")
        user_info.SetForegroundColour(COLORS["light"])
        
        # Logout button
        logout_btn = wx.Button(header_panel, label="Logout", size=(80, 28))
        logout_btn.Bind(wx.EVT_BUTTON, self.on_logout)
        
        header_sizer.Add(title, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 10)
        header_sizer.Add((0, 0), 1, wx.EXPAND)
        header_sizer.Add(user_info, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 10)
        header_sizer.Add(logout_btn, 0, wx.ALL | wx.ALIGN_CENTER_VERTICAL, 10)
        
        header_panel.SetSizer(header_sizer)
        main_sizer.Add(header_panel, 0, wx.EXPAND)
        
        # Dashboard content
        content_sizer = wx.BoxSizer(wx.HORIZONTAL)
        
        # Navigation panel on the left
        nav_panel = wx.Panel(self)
        nav_panel.SetBackgroundColour(COLORS["secondary"])
        
        nav_sizer = wx.BoxSizer(wx.VERTICAL)
        
        # Navigation title
        nav_title = wx.StaticText(nav_panel, label="Navigation")
        nav_title.SetFont(wx.Font(12, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        nav_sizer.Add(nav_title, 0, wx.ALL, 10)
        
        # Navigation buttons
        btn_size = (200, 40)
        
        # Books section
        self.books_header = wx.StaticText(nav_panel, label="Books Management")
        self.books_header.SetFont(wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        nav_sizer.Add(self.books_header, 0, wx.ALL, 5)
        
        self.view_books_btn = wx.Button(nav_panel, label="View Books", size=btn_size)
        self.add_book_btn = wx.Button(nav_panel, label="Add Book", size=btn_size)
        self.remove_book_btn = wx.Button(nav_panel, label="Remove Book", size=btn_size)
        
        nav_sizer.Add(self.view_books_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)
        nav_sizer.Add(self.add_book_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)
        nav_sizer.Add(self.remove_book_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)
        
        # Staff section
        self.staff_header = wx.StaticText(nav_panel, label="Staff Management")
        self.staff_header.SetFont(wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        nav_sizer.Add(self.staff_header, 0, wx.ALL, 5)
        
        self.view_staff_btn = wx.Button(nav_panel, label="View Staff", size=btn_size)
        self.add_staff_btn = wx.Button(nav_panel, label="Add Staff", size=btn_size)
        self.remove_staff_btn = wx.Button(nav_panel, label="Remove Staff", size=btn_size)
        
        nav_sizer.Add(self.view_staff_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)
        nav_sizer.Add(self.add_staff_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)
        nav_sizer.Add(self.remove_staff_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)

        self.students_header = wx.StaticText(nav_panel, label="Students Management")
        self.students_header.SetFont(wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        nav_sizer.Add(self.students_header, 0, wx.ALL, 5)
        
        self.view_students_btn = wx.Button(nav_panel, label="View Students", size=btn_size)
        self.add_student_btn = wx.Button(nav_panel, label="Add Student", size=btn_size)
        self.remove_student_btn = wx.Button(nav_panel, label="Remove Student", size=btn_size)
        
        nav_sizer.Add(self.view_students_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)
        nav_sizer.Add(self.add_student_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)
        nav_sizer.Add(self.remove_student_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)

        # Borrowing section
        self.borrowing_header = wx.StaticText(nav_panel, label="Borrowing Management")
        self.borrowing_header.SetFont(wx.Font(10, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        nav_sizer.Add(self.borrowing_header, 0, wx.ALL, 5)
        
        self.issue_book_btn = wx.Button(nav_panel, label="Issue Book", size=btn_size)
        self.return_book_btn = wx.Button(nav_panel, label="Return Book", size=btn_size)
        self.view_borrowings_btn = wx.Button(nav_panel, label="View Borrowings", size=btn_size)
        
        nav_sizer.Add(self.issue_book_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)
        nav_sizer.Add(self.return_book_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)
        nav_sizer.Add(self.view_borrowings_btn, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 5)


        
        # Bind button events
        self.view_books_btn.Bind(wx.EVT_BUTTON, self.on_view_books)
        self.add_book_btn.Bind(wx.EVT_BUTTON, self.on_add_book)
        self.remove_book_btn.Bind(wx.EVT_BUTTON, self.on_remove_book)
        self.view_staff_btn.Bind(wx.EVT_BUTTON, self.on_view_staff)
        self.add_staff_btn.Bind(wx.EVT_BUTTON, self.on_add_staff)
        self.remove_staff_btn.Bind(wx.EVT_BUTTON, self.on_remove_staff)
        self.view_students_btn.Bind(wx.EVT_BUTTON, self.on_view_students)
        self.add_student_btn.Bind(wx.EVT_BUTTON, self.on_add_student)
        self.remove_student_btn.Bind(wx.EVT_BUTTON, self.on_remove_student)
        self.issue_book_btn.Bind(wx.EVT_BUTTON, self.on_issue_book)
        self.return_book_btn.Bind(wx.EVT_BUTTON, self.on_return_book)
        self.view_borrowings_btn.Bind(wx.EVT_BUTTON, self.on_view_borrowings)
        
        nav_panel.SetSizer(nav_sizer)
        
        # Content area on the right
        self.content_panel = wx.Panel(self)
        self.content_panel.SetBackgroundColour(COLORS["light"])
        
        # Default welcome content
        self.content_sizer = wx.BoxSizer(wx.VERTICAL)
        
        welcome_title = wx.StaticText(self.content_panel, label="Welcome to Library Management System")
        welcome_title.SetFont(wx.Font(20, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        welcome_title.SetForegroundColour(COLORS["primary"])
        
        welcome_text = wx.StaticText(self.content_panel, label="Select an option from the navigation menu to get started.")
        
        self.content_sizer.Add((0, 30))
        self.content_sizer.Add(welcome_title, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        self.content_sizer.Add(welcome_text, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        
        self.content_panel.SetSizer(self.content_sizer)
        
        # Add nav and content to the content sizer
        content_sizer.Add(nav_panel, 0, wx.EXPAND)
        content_sizer.Add(self.content_panel, 1, wx.EXPAND)
        
        main_sizer.Add(content_sizer, 1, wx.EXPAND)
        
        # Status bar at the bottom
        status_panel = wx.Panel(self)
        status_panel.SetBackgroundColour(COLORS["gray"])
        
        status_sizer = wx.BoxSizer(wx.HORIZONTAL)
        self.status_text = wx.StaticText(status_panel, label="Ready")
        status_sizer.Add(self.status_text, 0, wx.ALL, 5)
        
        status_panel.SetSizer(status_sizer)
        main_sizer.Add(status_panel, 0, wx.EXPAND)
        
        self.SetSizer(main_sizer)
    
    def on_logout(self, event):
        self.frame.library_system.current_user = None
        self.frame.show_login()
    
    def clear_content(self):
        self.content_sizer.Clear(True)
        self.content_panel.SetBackgroundColour(COLORS["light"])
    
    def on_view_books(self, event):
        self.clear_content()
        
        # Get books from database
        books = self.frame.library_system.get_all_books()
        
        # Create grid for books
        grid = wx.grid.Grid(self.content_panel)
        grid.CreateGrid(len(books), 5)
        
        # Set column headers
        grid.SetColLabelValue(0, "ID")
        grid.SetColLabelValue(1, "Title")
        grid.SetColLabelValue(2, "Author")
        grid.SetColLabelValue(3, "ISBN")
        grid.SetColLabelValue(4, "Available/Total")
        
        # Set column widths
        grid.SetColSize(0, 50)
        grid.SetColSize(1, 250)
        grid.SetColSize(2, 150)
        grid.SetColSize(3, 120)
        grid.SetColSize(4, 120)
        
        # Populate grid with data
        for row, book in enumerate(books):
            grid.SetCellValue(row, 0, str(book['book_id']))
            grid.SetCellValue(row, 1, book['title'])
            grid.SetCellValue(row, 2, book['author'])
            grid.SetCellValue(row, 3, book['isbn'])
            grid.SetCellValue(row, 4, f"{book['available']}/{book['quantity']}")
        
        # Add components to content sizer
        title = wx.StaticText(self.content_panel, label="Books Inventory")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        
        self.content_sizer.Add(title, 0, wx.ALL, 10)
        self.content_sizer.Add(grid, 1, wx.EXPAND | wx.ALL, 10)
        
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()
        self.status_text.SetLabel(f"Displaying {len(books)} books")

    def on_add_book(self, event):
        self.clear_content()
        
        # Create form for adding a book
        form_sizer = wx.BoxSizer(wx.VERTICAL)
        
        title = wx.StaticText(self.content_panel, label="Add New Book")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        form_sizer.Add(title, 0, wx.ALL, 10)
        
        # Form fields
        field_sizer = wx.FlexGridSizer(rows=6, cols=2, vgap=10, hgap=10)
        
        # Title
        title_label = wx.StaticText(self.content_panel, label="Title:")
        self.title_ctrl = wx.TextCtrl(self.content_panel, size=(300, -1))
        field_sizer.Add(title_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.title_ctrl, 1, wx.EXPAND)
        
        # Author
        author_label = wx.StaticText(self.content_panel, label="Author:")
        self.author_ctrl = wx.TextCtrl(self.content_panel)
        field_sizer.Add(author_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.author_ctrl, 1, wx.EXPAND)
        
        # ISBN
        isbn_label = wx.StaticText(self.content_panel, label="ISBN:")
        self.isbn_ctrl = wx.TextCtrl(self.content_panel)
        field_sizer.Add(isbn_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.isbn_ctrl, 1, wx.EXPAND)
        
        # Publisher
        publisher_label = wx.StaticText(self.content_panel, label="Publisher:")
        self.publisher_ctrl = wx.TextCtrl(self.content_panel)
        field_sizer.Add(publisher_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.publisher_ctrl, 1, wx.EXPAND)
        
        # Year
        year_label = wx.StaticText(self.content_panel, label="Year Published:")
        self.year_ctrl = wx.TextCtrl(self.content_panel)
        field_sizer.Add(year_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.year_ctrl, 1, wx.EXPAND)
        
        # Quantity
        quantity_label = wx.StaticText(self.content_panel, label="Quantity:")
        self.quantity_ctrl = wx.SpinCtrl(self.content_panel, min=1, max=1000, initial=1)
        field_sizer.Add(quantity_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.quantity_ctrl, 1, wx.EXPAND)
        
        form_sizer.Add(field_sizer, 0, wx.ALL | wx.EXPAND, 10)
        
        # Submit button
        save_btn = wx.Button(self.content_panel, label="Add Book", size=(120, 35))
        save_btn.SetBackgroundColour(COLORS["accent"])
        save_btn.SetForegroundColour(COLORS["light"])
        save_btn.Bind(wx.EVT_BUTTON, self.on_add_book_submit)
        
        # Feedback message
        self.feedback_text = wx.StaticText(self.content_panel, label="")
        
        # Add to sizer
        btn_sizer = wx.BoxSizer(wx.HORIZONTAL)
        btn_sizer.Add(save_btn, 0, wx.ALIGN_CENTER_VERTICAL)
        btn_sizer.Add((20, 0))
        btn_sizer.Add(self.feedback_text, 0, wx.ALIGN_CENTER_VERTICAL)
        
        form_sizer.Add(btn_sizer, 0, wx.ALL, 10)
        
        self.content_sizer.Add(form_sizer, 1, wx.ALL | wx.EXPAND, 20)
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()
    
    def on_add_book_submit(self, event):
        # Get form values
        title = self.title_ctrl.GetValue()
        author = self.author_ctrl.GetValue()
        isbn = self.isbn_ctrl.GetValue()
        publisher = self.publisher_ctrl.GetValue()
        year = self.year_ctrl.GetValue()
        quantity = self.quantity_ctrl.GetValue()
        
        if not title:
            self.feedback_text.SetLabel("Title is required")
            self.feedback_text.SetForegroundColour(COLORS["danger"])
            return
        
        # Call add_book method from the library system
        success = self.frame.library_system.add_book_gui(title, author, isbn, publisher, year, quantity)
        
        if success:
            self.feedback_text.SetLabel("Book added successfully!")
            self.feedback_text.SetForegroundColour(COLORS["accent"])
            
            # Clear the form
            self.title_ctrl.Clear()
            self.author_ctrl.Clear()
            self.isbn_ctrl.Clear()
            self.publisher_ctrl.Clear()
            self.year_ctrl.Clear()
            self.quantity_ctrl.SetValue(1)
        else:
            self.feedback_text.SetLabel("Error adding book")
            self.feedback_text.SetForegroundColour(COLORS["danger"])

    def on_remove_book(self, event):
        self.clear_content()
        
        # Create UI for removing a book
        form_sizer = wx.BoxSizer(wx.VERTICAL)
        
        title = wx.StaticText(self.content_panel, label="Remove Book")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        form_sizer.Add(title, 0, wx.ALL, 10)
        
        # Book selection
        id_sizer = wx.BoxSizer(wx.HORIZONTAL)
        id_label = wx.StaticText(self.content_panel, label="Enter Book ID:")
        self.book_id_ctrl = wx.TextCtrl(self.content_panel, size=(100, -1))
        search_btn = wx.Button(self.content_panel, label="Find")
        
        id_sizer.Add(id_label, 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 10)
        id_sizer.Add(self.book_id_ctrl, 0, wx.RIGHT, 10)
        id_sizer.Add(search_btn, 0)
        
        form_sizer.Add(id_sizer, 0, wx.ALL, 10)
        
        # Book details panel
        self.book_details = wx.StaticText(self.content_panel, label="Enter a book ID and click Find")
        form_sizer.Add(self.book_details, 0, wx.ALL | wx.EXPAND, 10)
        
        # Remove button (initially disabled)
        self.remove_btn = wx.Button(self.content_panel, label="Remove Book", size=(120, 35))
        self.remove_btn.SetBackgroundColour(COLORS["danger"])
        self.remove_btn.SetForegroundColour(COLORS["light"])
        self.remove_btn.Disable()
        
        form_sizer.Add(self.remove_btn, 0, wx.ALL, 10)
        
        # Feedback message
        self.feedback_text = wx.StaticText(self.content_panel, label="")
        form_sizer.Add(self.feedback_text, 0, wx.ALL, 10)
        
        # Bind events
        search_btn.Bind(wx.EVT_BUTTON, self.on_find_book)
        self.remove_btn.Bind(wx.EVT_BUTTON, self.on_remove_book_submit)
        
        self.content_sizer.Add(form_sizer, 1, wx.ALL | wx.EXPAND, 20)
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()
    
    def on_find_book(self, event):
        book_id = self.book_id_ctrl.GetValue().strip()
        
        if not book_id.isdigit():
            self.book_details.SetLabel("Please enter a valid book ID (number)")
            self.remove_btn.Disable()
            return
        
        # Search for the book
        book = self.frame.library_system.get_book_by_id(int(book_id))
        
        if book:
            self.book_details.SetLabel(f"Title: {book['title']}\nAuthor: {book['author']}\nISBN: {book['isbn']}\nAvailable: {book['available']}/{book['quantity']}")
            self.remove_btn.Enable()
            self.current_book = book
        else:
            self.book_details.SetLabel(f"No book found with ID {book_id}")
            self.remove_btn.Disable()
    
    def on_remove_book_submit(self, event):
        # Confirm removal
        dialog = wx.MessageDialog(
            self, 
            f"Are you sure you want to remove '{self.current_book['title']}' by {self.current_book['author']}?", 
            "Confirm Removal", 
            wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION
        )
        
        if dialog.ShowModal() == wx.ID_YES:
            # Remove the book
            success = self.frame.library_system.remove_book_gui(self.current_book['book_id'])
            
            if success:
                self.feedback_text.SetLabel("Book removed successfully!")
                self.feedback_text.SetForegroundColour(COLORS["accent"])
                self.book_details.SetLabel("Book has been removed")
                self.remove_btn.Disable()
                self.book_id_ctrl.Clear()
            else:
                self.feedback_text.SetLabel("Error removing book")
                self.feedback_text.SetForegroundColour(COLORS["danger"])

    def on_view_students(self, event):
        self.clear_content()
        
        # Get students from database
        students = self.frame.library_system.get_all_students()
        
        # Create grid for students
        grid = wx.grid.Grid(self.content_panel)
        grid.CreateGrid(len(students), 6)
        
        # Set column headers
        grid.SetColLabelValue(0, "ID")
        grid.SetColLabelValue(1, "Name")
        grid.SetColLabelValue(2, "Email")
        grid.SetColLabelValue(3, "Phone")
        grid.SetColLabelValue(4, "Course")
        grid.SetColLabelValue(5, "Year")
        
        # Set column widths
        grid.SetColSize(0, 50)
        grid.SetColSize(1, 150)
        grid.SetColSize(2, 200)
        grid.SetColSize(3, 120)
        grid.SetColSize(4, 100)
        grid.SetColSize(5, 80)
        
        # Populate grid with data
        for row, student in enumerate(students):
            grid.SetCellValue(row, 0, str(student['student_id']))
            grid.SetCellValue(row, 1, student['full_name'])
            grid.SetCellValue(row, 2, student['email'])
            grid.SetCellValue(row, 3, student['phone'])
            grid.SetCellValue(row, 4, student['course'])
            grid.SetCellValue(row, 5, str(student['year_of_study']))
        
        # Add components to content sizer
        title = wx.StaticText(self.content_panel, label="Student Directory")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        
        self.content_sizer.Add(title, 0, wx.ALL, 10)
        self.content_sizer.Add(grid, 1, wx.EXPAND | wx.ALL, 10)
        
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()
        self.status_text.SetLabel(f"Displaying {len(students)} students")

    def on_add_student(self, event):
        self.clear_content()
        
        # Create form for adding student
        form_sizer = wx.BoxSizer(wx.VERTICAL)
        
        title = wx.StaticText(self.content_panel, label="Add New Student")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        form_sizer.Add(title, 0, wx.ALL, 10)
        
        # Form fields
        field_sizer = wx.FlexGridSizer(rows=5, cols=2, vgap=10, hgap=10)
        
        # Name
        name_label = wx.StaticText(self.content_panel, label="Full Name:")
        self.name_ctrl = wx.TextCtrl(self.content_panel, size=(300, -1))
        field_sizer.Add(name_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.name_ctrl, 1, wx.EXPAND)
        
        # Email
        email_label = wx.StaticText(self.content_panel, label="Email:")
        self.email_ctrl = wx.TextCtrl(self.content_panel)
        field_sizer.Add(email_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.email_ctrl, 1, wx.EXPAND)

        phone_label = wx.StaticText(self.content_panel, label="Phone:")
        self.phone_ctrl = wx.TextCtrl(self.content_panel)
        field_sizer.Add(phone_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.phone_ctrl, 1, wx.EXPAND)
        
        # Course
        course_label = wx.StaticText(self.content_panel, label="Course:")
        self.course_ctrl = wx.TextCtrl(self.content_panel)
        field_sizer.Add(course_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.course_ctrl, 1, wx.EXPAND)
        
        # Year of Study
        year_label = wx.StaticText(self.content_panel, label="Year of Study:")
        self.year_ctrl = wx.SpinCtrl(self.content_panel, min=1, max=5, initial=1)
        field_sizer.Add(year_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.year_ctrl, 1, wx.EXPAND)
        
        form_sizer.Add(field_sizer, 0, wx.ALL | wx.EXPAND, 10)
        
        # Submit button
        save_btn = wx.Button(self.content_panel, label="Add Student", size=(120, 35))
        save_btn.SetBackgroundColour(COLORS["accent"])
        save_btn.SetForegroundColour(COLORS["light"])
        save_btn.Bind(wx.EVT_BUTTON, self.on_add_student_submit)

        self.feedback_text = wx.StaticText(self.content_panel, label="")
        
        # Add to sizer
        btn_sizer = wx.BoxSizer(wx.HORIZONTAL)
        btn_sizer.Add(save_btn, 0, wx.ALIGN_CENTER_VERTICAL)
        btn_sizer.Add((20, 0))
        btn_sizer.Add(self.feedback_text, 0, wx.ALIGN_CENTER_VERTICAL)
        
        form_sizer.Add(btn_sizer, 0, wx.ALL, 10)
        
        self.content_sizer.Add(form_sizer, 1, wx.ALL | wx.EXPAND, 20)
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()
    
    def on_add_student_submit(self, event):
        # Get form values
        name = self.name_ctrl.GetValue()
        email = self.email_ctrl.GetValue()
        phone = self.phone_ctrl.GetValue()
        course = self.course_ctrl.GetValue()
        year = self.year_ctrl.GetValue()
        
        if not name:
            self.feedback_text.SetLabel("Name is required")
            self.feedback_text.SetForegroundColour(COLORS["danger"])
            return
        
        # Call add_student method from the library system
        success = self.frame.library_system.add_student(name, email, phone, course, year)
        
        if success:
            self.feedback_text.SetLabel("Student added successfully!")
            self.feedback_text.SetForegroundColour(COLORS["accent"])
            
            # Clear the form
            self.name_ctrl.Clear()
            self.email_ctrl.Clear()
            self.phone_ctrl.Clear()
            self.course_ctrl.Clear()
            self.year_ctrl.SetValue(1)
        else:
            self.feedback_text.SetLabel("Error adding student")
            self.feedback_text.SetForegroundColour(COLORS["danger"])

    def on_remove_student(self, event):
        self.clear_content()
        
        # Create UI for removing a student
        form_sizer = wx.BoxSizer(wx.VERTICAL)
        
        title = wx.StaticText(self.content_panel, label="Remove Student")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        form_sizer.Add(title, 0, wx.ALL, 10)
        
        # Student selection
        id_sizer = wx.BoxSizer(wx.HORIZONTAL)
        id_label = wx.StaticText(self.content_panel, label="Enter Student ID:")
        self.student_id_ctrl = wx.TextCtrl(self.content_panel, size=(100, -1))
        search_btn = wx.Button(self.content_panel, label="Find")
        id_sizer.Add(id_label, 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 10)
        id_sizer.Add(self.student_id_ctrl, 0, wx.RIGHT, 10)
        id_sizer.Add(search_btn, 0)
        
        form_sizer.Add(id_sizer, 0, wx.ALL, 10)
        
        # Student details panel
        self.student_details = wx.StaticText(self.content_panel, label="Enter a student ID and click Find")
        form_sizer.Add(self.student_details, 0, wx.ALL | wx.EXPAND, 10)
        
        # Remove button (initially disabled)
        self.remove_btn = wx.Button(self.content_panel, label="Remove Student", size=(120, 35))
        self.remove_btn.SetBackgroundColour(COLORS["danger"])
        self.remove_btn.SetForegroundColour(COLORS["light"])
        self.remove_btn.Disable()
        
        form_sizer.Add(self.remove_btn, 0, wx.ALL, 10)
        
        # Feedback message
        self.feedback_text = wx.StaticText(self.content_panel, label="")
        form_sizer.Add(self.feedback_text, 0, wx.ALL, 10)
        search_btn.Bind(wx.EVT_BUTTON, self.on_find_student)
        self.remove_btn.Bind(wx.EVT_BUTTON, self.on_remove_student_submit)
        
        self.content_sizer.Add(form_sizer, 1, wx.ALL | wx.EXPAND, 20)
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()
    
    def on_find_student(self, event):
        student_id = self.student_id_ctrl.GetValue().strip()
        
        if not student_id.isdigit():
            self.student_details.SetLabel("Please enter a valid student ID (number)")
            self.remove_btn.Disable()
            return
        
        # Search for the student
        student = self.frame.library_system.get_student_by_id(int(student_id))
        
        if student:
            self.student_details.SetLabel(
                f"Name: {student['full_name']}\nEmail: {student['email']}\nPhone: {student['phone']}\n"
                f"Course: {student['course']}\nYear: {student['year_of_study']}"
            )
            self.remove_btn.Enable()
            self.current_student = student
        else:
            self.student_details.SetLabel(f"No student found with ID {student_id}")
            self.remove_btn.Disable()
    
    def on_remove_student_submit(self, event):
        # Confirm removal
        dialog = wx.MessageDialog(
            self, 
            f"Are you sure you want to remove '{self.current_student['full_name']}' from students?", 
            "Confirm Removal", 
            wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION
        )
        
        if dialog.ShowModal() == wx.ID_YES:
            # Remove the student
            success = self.frame.library_system.remove_student(self.current_student['student_id'])
            
            if success:
                self.feedback_text.SetLabel("Student removed successfully!")
                self.feedback_text.SetForegroundColour(COLORS["accent"])
                self.student_details.SetLabel("Student has been removed")
                self.remove_btn.Disable()
                self.student_id_ctrl.Clear()
            else:
                self.feedback_text.SetLabel("Error removing student")
                self.feedback_text.SetForegroundColour(COLORS["danger"])
        
        dialog.Destroy()
    
    def on_view_staff(self, event):
        self.clear_content()
        
        # Get staff from database
        staff = self.frame.library_system.get_all_staff()
        
        # Create grid for staff
        grid = wx.grid.Grid(self.content_panel)
        grid.CreateGrid(len(staff), 5)
        
        # Set column headers
        grid.SetColLabelValue(0, "ID")
        grid.SetColLabelValue(1, "Name")
        grid.SetColLabelValue(2, "Position")
        grid.SetColLabelValue(3, "Email")
        grid.SetColLabelValue(4, "Phone")
        
        # Set column widths
        grid.SetColSize(0, 50)
        grid.SetColSize(1, 150)
        grid.SetColSize(2, 120)
        grid.SetColSize(3, 200)
        grid.SetColSize(4, 120)
        
        # Populate grid with data
        for row, person in enumerate(staff):
            grid.SetCellValue(row, 0, str(person['staff_id']))
            grid.SetCellValue(row, 1, person['full_name'])
            grid.SetCellValue(row, 2, person['position'])
            grid.SetCellValue(row, 3, person['email'])
            grid.SetCellValue(row, 4, person['phone'])
        
        # Add components to content sizer
        title = wx.StaticText(self.content_panel, label="Staff Directory")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        
        self.content_sizer.Add(title, 0, wx.ALL, 10)
        self.content_sizer.Add(grid, 1, wx.EXPAND | wx.ALL, 10)
        
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()
        self.status_text.SetLabel(f"Displaying {len(staff)} staff members")

    def on_add_staff(self, event):
        self.clear_content()
        
        # Create form for adding staff
        form_sizer = wx.BoxSizer(wx.VERTICAL)
        
        title = wx.StaticText(self.content_panel, label="Add New Staff")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        form_sizer.Add(title, 0, wx.ALL, 10)
        
        # Form fields
        field_sizer = wx.FlexGridSizer(rows=5, cols=2, vgap=10, hgap=10)
        
        # Name
        name_label = wx.StaticText(self.content_panel, label="Full Name:")
        self.name_ctrl = wx.TextCtrl(self.content_panel, size=(300, -1))
        field_sizer.Add(name_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.name_ctrl, 1, wx.EXPAND)
        
        # Position
        position_label = wx.StaticText(self.content_panel, label="Position:")
        self.position_ctrl = wx.TextCtrl(self.content_panel)
        field_sizer.Add(position_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.position_ctrl, 1, wx.EXPAND)
        
        # Email
        email_label = wx.StaticText(self.content_panel, label="Email:")
        self.email_ctrl = wx.TextCtrl(self.content_panel)
        field_sizer.Add(email_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.email_ctrl, 1, wx.EXPAND)
        
        # Phone
        phone_label = wx.StaticText(self.content_panel, label="Phone:")
        self.phone_ctrl = wx.TextCtrl(self.content_panel)
        field_sizer.Add(phone_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.phone_ctrl, 1, wx.EXPAND)
        
        # Hire Date
        date_label = wx.StaticText(self.content_panel, label="Date Hired:")
        self.date_ctrl = wx.adv.DatePickerCtrl(self.content_panel)
        field_sizer.Add(date_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.date_ctrl, 1, wx.EXPAND)
        
        form_sizer.Add(field_sizer, 0, wx.ALL | wx.EXPAND, 10)
        
        # Submit button
        save_btn = wx.Button(self.content_panel, label="Add Staff", size=(120, 35))
        save_btn.SetBackgroundColour(COLORS["accent"])
        save_btn.SetForegroundColour(COLORS["light"])
        save_btn.Bind(wx.EVT_BUTTON, self.on_add_staff_submit)
        
        # Feedback message
        self.feedback_text = wx.StaticText(self.content_panel, label="")
        
        # Add to sizer
        btn_sizer = wx.BoxSizer(wx.HORIZONTAL)
        btn_sizer.Add(save_btn, 0, wx.ALIGN_CENTER_VERTICAL)
        btn_sizer.Add((20, 0))
        btn_sizer.Add(self.feedback_text, 0, wx.ALIGN_CENTER_VERTICAL)
        
        form_sizer.Add(btn_sizer, 0, wx.ALL, 10)
        
        self.content_sizer.Add(form_sizer, 1, wx.ALL | wx.EXPAND, 20)
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()
    
    def on_add_staff_submit(self, event):
        # Get form values
        name = self.name_ctrl.GetValue()
        position = self.position_ctrl.GetValue()
        email = self.email_ctrl.GetValue()
        phone = self.phone_ctrl.GetValue()
        
        # Get date from date picker
        date = self.date_ctrl.GetValue()
        hire_date = f"{date.GetYear()}-{date.GetMonth()+1:02d}-{date.GetDay():02d}"
        
        if not name:
            self.feedback_text.SetLabel("Name is required")
            self.feedback_text.SetForegroundColour(COLORS["danger"])
            return
        
        # Call add_staff method from the library system
        success = self.frame.library_system.add_staff_gui(name, position, email, phone, hire_date)
        
        if success:
            self.feedback_text.SetLabel("Staff member added successfully!")
            self.feedback_text.SetForegroundColour(COLORS["accent"])
            
            # Clear the form
            self.name_ctrl.Clear()
            self.position_ctrl.Clear()
            self.email_ctrl.Clear()
            self.phone_ctrl.Clear()
        else:
            self.feedback_text.SetLabel("Error adding staff member")
            self.feedback_text.SetForegroundColour(COLORS["danger"])

    def on_remove_staff(self, event):
        self.clear_content()
        
        # Create UI for removing a staff member
        form_sizer = wx.BoxSizer(wx.VERTICAL)
        
        title = wx.StaticText(self.content_panel, label="Remove Staff Member")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        form_sizer.Add(title, 0, wx.ALL, 10)
        
        # Staff selection
        id_sizer = wx.BoxSizer(wx.HORIZONTAL)
        id_label = wx.StaticText(self.content_panel, label="Enter Staff ID:")
        self.staff_id_ctrl = wx.TextCtrl(self.content_panel, size=(100, -1))
        search_btn = wx.Button(self.content_panel, label="Find")
        
        id_sizer.Add(id_label, 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 10)
        id_sizer.Add(self.staff_id_ctrl, 0, wx.RIGHT, 10)
        id_sizer.Add(search_btn, 0)
        
        form_sizer.Add(id_sizer, 0, wx.ALL, 10)
        
        # Staff details panel
        self.staff_details = wx.StaticText(self.content_panel, label="Enter a staff ID and click Find")
        form_sizer.Add(self.staff_details, 0, wx.ALL | wx.EXPAND, 10)
        
        # Remove button (initially disabled)
        self.remove_btn = wx.Button(self.content_panel, label="Remove Staff", size=(120, 35))
        self.remove_btn.SetBackgroundColour(COLORS["danger"])
        self.remove_btn.SetForegroundColour(COLORS["light"])
        self.remove_btn.Disable()
        
        form_sizer.Add(self.remove_btn, 0, wx.ALL, 10)
        
        # Feedback message
        self.feedback_text = wx.StaticText(self.content_panel, label="")
        form_sizer.Add(self.feedback_text, 0, wx.ALL, 10)
        
        # Bind events
        search_btn.Bind(wx.EVT_BUTTON, self.on_find_staff)
        self.remove_btn.Bind(wx.EVT_BUTTON, self.on_remove_staff_submit)
        
        self.content_sizer.Add(form_sizer, 1, wx.ALL | wx.EXPAND, 20)
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()
    
    def on_find_staff(self, event):
        staff_id = self.staff_id_ctrl.GetValue().strip()
        
        if not staff_id.isdigit():
            self.staff_details.SetLabel("Please enter a valid staff ID (number)")
            self.remove_btn.Disable()
            return
        
        # Search for the staff member
        staff = self.frame.library_system.get_staff_by_id(int(staff_id))
        
        if staff:
            self.staff_details.SetLabel(f"Name: {staff['full_name']}\nPosition: {staff['position']}\nEmail: {staff['email']}\nPhone: {staff['phone']}")
            self.remove_btn.Enable()
            self.current_staff = staff
        else:
            self.staff_details.SetLabel(f"No staff found with ID {staff_id}")
            self.remove_btn.Disable()
    
    def on_remove_staff_submit(self, event):
        # Confirm removal
        dialog = wx.MessageDialog(
            self, 
            f"Are you sure you want to remove '{self.current_staff['full_name']}' from staff?", 
            "Confirm Removal", 
            wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION
        )
        
        if dialog.ShowModal() == wx.ID_YES:
            # Remove the staff member
            success = self.frame.library_system.remove_staff_gui(self.current_staff['staff_id'])
            
            if success:
                self.feedback_text.SetLabel("Staff member removed successfully!")
                self.feedback_text.SetForegroundColour(COLORS["accent"])
                self.staff_details.SetLabel("Staff member has been removed")
                self.remove_btn.Disable()
                self.staff_id_ctrl.Clear()
            else:
                self.feedback_text.SetLabel("Error removing staff member")
                self.feedback_text.SetForegroundColour(COLORS["danger"])

    def on_issue_book(self, event):
        self.clear_content()
        
        # Create form for issuing a book
        form_sizer = wx.BoxSizer(wx.VERTICAL)
        
        title = wx.StaticText(self.content_panel, label="Issue Book")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        form_sizer.Add(title, 0, wx.ALL, 10)
        
        # Form fields
        field_sizer = wx.FlexGridSizer(rows=2, cols=2, vgap=10, hgap=10)
        
        # Student ID
        student_id_label = wx.StaticText(self.content_panel, label="Student ID:")
        self.student_id_ctrl = wx.TextCtrl(self.content_panel, size=(100, -1))
        field_sizer.Add(student_id_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.student_id_ctrl, 1, wx.EXPAND)
        
        # Book ID
        book_id_label = wx.StaticText(self.content_panel, label="Book ID:")
        self.book_id_ctrl = wx.TextCtrl(self.content_panel, size=(100, -1))
        field_sizer.Add(book_id_label, 0, wx.ALIGN_CENTER_VERTICAL)
        field_sizer.Add(self.book_id_ctrl, 1, wx.EXPAND)
        form_sizer.Add(field_sizer, 0, wx.ALL | wx.EXPAND, 10)
        
        # Submit button
        issue_btn = wx.Button(self.content_panel, label="Issue Book", size=(120, 35))
        issue_btn.SetBackgroundColour(COLORS["accent"])
        issue_btn.SetForegroundColour(COLORS["light"])
        issue_btn.Bind(wx.EVT_BUTTON, self.on_issue_book_submit)
        
        # Feedback message
        self.feedback_text = wx.StaticText(self.content_panel, label="")
        
        # Add to sizer
        btn_sizer = wx.BoxSizer(wx.HORIZONTAL)
        btn_sizer.Add(issue_btn, 0, wx.ALIGN_CENTER_VERTICAL)
        btn_sizer.Add((20, 0))
        btn_sizer.Add(self.feedback_text, 0, wx.ALIGN_CENTER_VERTICAL)
        
        form_sizer.Add(btn_sizer, 0, wx.ALL, 10)
        
        self.content_sizer.Add(form_sizer, 1, wx.ALL | wx.EXPAND, 20)
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()

    def on_issue_book_submit(self, event):
        student_id = self.student_id_ctrl.GetValue().strip()
        book_id = self.book_id_ctrl.GetValue().strip()
        
        if not student_id.isdigit() or not book_id.isdigit():
            self.feedback_text.SetLabel("Please enter valid numeric IDs")
            self.feedback_text.SetForegroundColour(COLORS["danger"])
            return
        
        # Call issue_book method
        success, message = self.frame.library_system.issue_book(int(student_id), int(book_id))
        
        if success:
            self.feedback_text.SetLabel(message)
            self.feedback_text.SetForegroundColour(COLORS["accent"])
            self.student_id_ctrl.Clear()
            self.book_id_ctrl.Clear()
        else:
            self.feedback_text.SetLabel(message)
            self.feedback_text.SetForegroundColour(COLORS["danger"])

    def on_return_book(self, event):
        self.clear_content()
        
        # Create form for returning a book
        form_sizer = wx.BoxSizer(wx.VERTICAL)
        
        title = wx.StaticText(self.content_panel, label="Return Book")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        form_sizer.Add(title, 0, wx.ALL, 10)
        
        # Borrowing ID
        id_sizer = wx.BoxSizer(wx.HORIZONTAL)
        id_label = wx.StaticText(self.content_panel, label="Borrowing ID:")
        self.borrowing_id_ctrl = wx.TextCtrl(self.content_panel, size=(100, -1))
        search_btn = wx.Button(self.content_panel, label="Find")
        
        id_sizer.Add(id_label, 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 10)
        id_sizer.Add(self.borrowing_id_ctrl, 0, wx.RIGHT, 10)
        id_sizer.Add(search_btn, 0)
        
        form_sizer.Add(id_sizer, 0, wx.ALL, 10)
        
        # Borrowing details panel
        self.borrowing_details = wx.StaticText(self.content_panel, label="Enter a borrowing ID and click Find")
        form_sizer.Add(self.borrowing_details, 0, wx.ALL | wx.EXPAND, 10)
        self.return_btn = wx.Button(self.content_panel, label="Return Book", size=(120, 35))
        self.return_btn.SetBackgroundColour(COLORS["accent"])
        self.return_btn.SetForegroundColour(COLORS["light"])
        self.return_btn.Disable()
        
        form_sizer.Add(self.return_btn, 0, wx.ALL, 10)
        
        # Feedback message
        self.feedback_text = wx.StaticText(self.content_panel, label="")
        form_sizer.Add(self.feedback_text, 0, wx.ALL, 10)
        
        # Bind events
        search_btn.Bind(wx.EVT_BUTTON, self.on_find_borrowing)
        self.return_btn.Bind(wx.EVT_BUTTON, self.on_return_book_submit)
        
        self.content_sizer.Add(form_sizer, 1, wx.ALL | wx.EXPAND, 20)
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()

    def on_find_borrowing(self, event):
        borrowing_id = self.borrowing_id_ctrl.GetValue().strip()
        
        if not borrowing_id.isdigit():
            self.borrowing_details.SetLabel("Please enter a valid borrowing ID (number)")
            self.return_btn.Disable()
            return
        
        # Search for the borrowing
        borrowing = self.frame.library_system.get_borrowing_by_id(int(borrowing_id))
        
        if borrowing and borrowing['return_date'] is None:
            student = self.frame.library_system.get_student_by_id(borrowing['student_id'])
            book = self.frame.library_system.get_book_by_id(borrowing['book_id'])
            self.borrowing_details.SetLabel(
                f"Student: {student['full_name']}\nBook: {book['title']}\nIssue Date: {borrowing['issue_date']}\n"
                f"Due Date: {borrowing['due_date']}"
            )
            self.return_btn.Enable()
            self.current_borrowing = borrowing
        else:
            self.borrowing_details.SetLabel(f"No active borrowing found with ID {borrowing_id}")
            self.return_btn.Disable()
    def on_return_book_submit(self, event):
        # Confirm return
        dialog = wx.MessageDialog(
            self, 
            "Are you sure you want to return this book?", 
            "Confirm Return", 
            wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION
        )
        
        if dialog.ShowModal() == wx.ID_YES:
            # Return the book
            success, message = self.frame.library_system.return_book(self.current_borrowing['borrowing_id'])
            
            if success:
                self.feedback_text.SetLabel(message)
                self.feedback_text.SetForegroundColour(COLORS["accent"])
                self.borrowing_details.SetLabel("Book has been returned")
                self.return_btn.Disable()
                self.borrowing_id_ctrl.Clear()
            else:
                self.feedback_text.SetLabel(message)
                self.feedback_text.SetForegroundColour(COLORS["danger"])
        
        dialog.Destroy()

    def on_view_borrowings(self, event):
        self.clear_content()
        
        # Get borrowings from database
        borrowings = self.frame.library_system.get_all_borrowings()
        
        # Create grid for borrowings
        grid = wx.grid.Grid(self.content_panel)
        grid.CreateGrid(len(borrowings), 7)
        
        # Set column headers
        grid.SetColLabelValue(0, "Borrowing ID")
        grid.SetColLabelValue(1, "Student")
        grid.SetColLabelValue(2, "Book")
        grid.SetColLabelValue(3, "Issue Date")
        grid.SetColLabelValue(4, "Due Date")
        grid.SetColLabelValue(5, "Return Date")
        grid.SetColLabelValue(6, "Fine")
        
        # Set column widths
        grid.SetColSize(0, 80)
        grid.SetColSize(1, 150)
        grid.SetColSize(2, 200)
        grid.SetColSize(3, 100)
        grid.SetColSize(4, 100)
        grid.SetColSize(5, 100)
        grid.SetColSize(6, 80)
        
        # Populate grid with data
        for row, borrowing in enumerate(borrowings):
            student = self.frame.library_system.get_student_by_id(borrowing['student_id'])
            book = self.frame.library_system.get_book_by_id(borrowing['book_id'])
            grid.SetCellValue(row, 0, str(borrowing['borrowing_id']))
            grid.SetCellValue(row, 1, student['full_name'])
            grid.SetCellValue(row, 2, book['title'])
            grid.SetCellValue(row, 3, str(borrowing['issue_date']))
            grid.SetCellValue(row, 4, str(borrowing['due_date']))
            grid.SetCellValue(row, 5, str(borrowing['return_date']) if borrowing['return_date'] else "")
            grid.SetCellValue(row, 6, str(borrowing['fine']) if borrowing['fine'] else "0")
        
        # Add components to content sizer
        title = wx.StaticText(self.content_panel, label="Borrowing Records")
        title.SetFont(wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
        
        self.content_sizer.Add(title, 0, wx.ALL, 10)
        self.content_sizer.Add(grid, 1, wx.EXPAND | wx.ALL, 10)
        self.content_panel.SetSizerAndFit(self.content_sizer)
        self.content_panel.Layout()
        self.status_text.SetLabel(f"Displaying {len(borrowings)} borrowing records")


class LibraryManagementSystemGUI(wx.Frame):
    def __init__(self, parent, title):
        super(LibraryManagementSystemGUI, self).__init__(
            parent, 
            title=title,
            size=(1024, 768)
        )
        
        # Initialize library system
        self.library_system = LibrarySystem()
        
        # Main panel to contain everything
        self.main_panel = wx.Panel(self)
        
        # Create the sizer for the main panel
        self.sizer = wx.BoxSizer(wx.VERTICAL)
        self.main_panel.SetSizer(self.sizer)
        
        # Create panels for different views (pass self as frame)
        self.login_panel = LoginPanel(self.main_panel, self)
        self.dashboard_panel = None
        
        # Add the login panel to the sizer
        self.sizer.Add(self.login_panel, 1, wx.EXPAND)
        
        # Set minimum size for the window
        self.SetMinSize((800, 600))
        
        # Center the window
        self.Centre()
        
        # Show the frame
        self.Show()
    
    def show_login(self):
        # Remove any existing panels
        self.sizer.Clear(True)
        
        # Create and add the login panel (pass self as frame)
        self.login_panel = LoginPanel(self.main_panel, self)
        self.sizer.Add(self.login_panel, 1, wx.EXPAND)
        
        # Refresh layout
        self.main_panel.Layout()
    
    def show_dashboard(self):
        # Remove any existing panels
        self.sizer.Clear(True)
        
        # Create and add the dashboard panel (pass self as frame)
        self.dashboard_panel = DashboardPanel(self.main_panel, self)
        self.sizer.Add(self.dashboard_panel, 1, wx.EXPAND)
        
        # Refresh layout
        self.main_panel.Layout()


class LibrarySystem:
    def __init__(self):
        try:
            self.connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                database="library_management"
            )
            self.cursor = self.connection.cursor(dictionary=True)
            print("Connected to database successfully!")
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            wx.MessageBox(f"Database connection failed: {err}", "Error", wx.OK | wx.ICON_ERROR)
            sys.exit(1)
        
        self.current_user = None
    
    def authenticate(self, username, password):
        query = "SELECT * FROM admin WHERE username = %s AND password = %s"
        self.cursor.execute(query, (username, password))
        user = self.cursor.fetchone()
        
        if user:
            self.current_user = user
            return True
        return False
    
    def get_all_books(self):
        query = "SELECT * FROM books ORDER BY title"
        self.cursor.execute(query)
        return self.cursor.fetchall()
    
    def get_book_by_id(self, book_id):
        query = "SELECT * FROM books WHERE book_id = %s"
        self.cursor.execute(query, (book_id,))
        return self.cursor.fetchone()
    
    def add_book_gui(self, title, author, isbn, publisher, year, quantity):
        try:
            year = int(year) if year else None
            quantity = int(quantity) if quantity else 1
            
            query = """
            INSERT INTO books (title, author, isbn, publisher, year_published, quantity, available)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            self.cursor.execute(query, (title, author, isbn, publisher, year, quantity, quantity))
            self.connection.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error adding book: {err}")
            return False
    
    def remove_book_gui(self, book_id):
        try:
            query = "DELETE FROM books WHERE book_id = %s"
            self.cursor.execute(query, (book_id,))
            self.connection.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error removing book: {err}")
            return False
    
    def get_all_staff(self):
        query = "SELECT * FROM staff ORDER BY full_name"
        self.cursor.execute(query)
        return self.cursor.fetchall()
    
    def get_staff_by_id(self, staff_id):
        query = "SELECT * FROM staff WHERE staff_id = %s"
        self.cursor.execute(query, (staff_id,))
        return self.cursor.fetchone()
   
    def get_all_students(self):
        self.cursor.execute("SELECT * FROM students ORDER BY full_name")
        return self.cursor.fetchall()
    
    def get_student_by_id(self, student_id):
        query = "SELECT * FROM students WHERE student_id = %s"
        self.cursor.execute(query, (student_id,))
        return self.cursor.fetchone()

    def add_student(self, full_name, email, phone, course, year_of_study):
        try:
            query = """
            INSERT INTO students (full_name, email, phone, course, year_of_study)
            VALUES (%s, %s, %s, %s, %s)
            """
            self.cursor.execute(query, (full_name, email, phone, course, year_of_study))
            self.connection.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error adding student: {err}")
            return False

    def remove_student(self, student_id):
        try:
            query = "DELETE FROM students WHERE student_id = %s"
            self.cursor.execute(query, (student_id,))
            self.connection.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error removing student: {err}")
            return False

    def issue_book(self, student_id, book_id):
        try:
            # Check book availability
            book = self.get_book_by_id(book_id)
            if not book or book['available'] <= 0:
                return False, "Book not available"

            issue_date = datetime.now().date()
            due_date = issue_date + timedelta(days=14)  # 2 weeks loan
            query = """
            INSERT INTO borrowings (student_id, book_id, issue_date, due_date)
            VALUES (%s, %s, %s, %s)
            """
            self.cursor.execute(query, (student_id, book_id, issue_date, due_date))

            # Decrease available count
            self.cursor.execute("UPDATE books SET available = available - 1 WHERE book_id = %s", (book_id,))
            self.connection.commit()
            return True, "Book issued successfully"
        except mysql.connector.Error as err:
            print(f"Error issuing book: {err}")
            return False, str(err)

    def return_book(self, borrowing_id):
        try:
            # Get borrowing details
            self.cursor.execute("SELECT * FROM borrowings WHERE borrowing_id = %s", (borrowing_id,))
            borrowing = self.cursor.fetchone()
            if not borrowing or borrowing['return_date'] is not None:
                return False, "Invalid borrowing or already returned"

            return_date = datetime.now().date()
            fine = 0
            due_date = borrowing['due_date']
            if return_date > due_date:
                fine_days = (return_date - due_date).days
                fine = fine_days * 5  # Example fine: ₹5 per late day

            # Update borrowing
            query = """
            UPDATE borrowings SET return_date = %s, fine = %s WHERE borrowing_id = %s
            """
            self.cursor.execute(query, (return_date, fine, borrowing_id))

            # Increase book availability
            self.cursor.execute("UPDATE books SET available = available + 1 WHERE book_id = %s", (borrowing['book_id'],))

            # If fine > 0, add fine record
            if fine > 0:
                self.cursor.execute(
                    "INSERT INTO fines (borrowing_id, amount) VALUES (%s, %s)",
                    (borrowing_id, fine)
                )

            self.connection.commit()
            return True, f"Book returned. Fine: ₹{fine}"
        except mysql.connector.Error as err:
            print(f"Error returning book: {err}")
            return False, str(err)
    
    def add_staff_gui(self, name, position, email, phone, hire_date):
        try:
            query = """
            INSERT INTO staff (full_name, position, email, phone, date_hired)
            VALUES (%s, %s, %s, %s, %s)
            """
            self.cursor.execute(query, (name, position, email, phone, hire_date))
            self.connection.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error adding staff: {err}")
            return False
    
    def remove_staff_gui(self, staff_id):
        try:
            query = "DELETE FROM staff WHERE staff_id = %s"
            self.cursor.execute(query, (staff_id,))
            self.connection.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error removing staff: {err}")
            return False
    
    def __del__(self):
        if hasattr(self, 'connection') and self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
            print("Database connection closed.")

    def get_all_students(self):
        self.cursor.execute("SELECT * FROM students ORDER BY full_name")
        return self.cursor.fetchall()
    
    def add_student(self, full_name, email, phone, course, year_of_study):
        try:
            query = """
            INSERT INTO students (full_name, email, phone, course, year_of_study)
            VALUES (%s, %s, %s, %s, %s)
            """
            self.cursor.execute(query, (full_name, email, phone, course, year_of_study))
            self.connection.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error adding student: {err}")
            return False
   
    def remove_student(self, student_id):
        try:
            query = "DELETE FROM students WHERE student_id = %s"
            self.cursor.execute(query, (student_id,))
            self.connection.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error removing student: {err}")
            return False
        

    def issue_book(self, student_id, book_id):
        try:
            # Check book availability
            book = self.get_book_by_id(book_id)
            if not book or book['available'] <= 0:
                return False, "Book not available"

            issue_date = datetime.now().date()
            due_date = issue_date + timedelta(days=14)  # 2 weeks loan
            query = """
            INSERT INTO borrowings (student_id, book_id, issue_date, due_date)
            VALUES (%s, %s, %s, %s)
            """
            self.cursor.execute(query, (student_id, book_id, issue_date, due_date))

            # Decrease available count
            self.cursor.execute("UPDATE books SET available = available - 1 WHERE book_id = %s", (book_id,))
            self.connection.commit()
            return True, "Book issued successfully"
        except mysql.connector.Error as err:
            print(f"Error issuing book: {err}")
            return False, str(err)
        
    def return_book(self, borrowing_id):
        try:
            # Get borrowing details
            self.cursor.execute("SELECT * FROM borrowings WHERE borrowing_id = %s", (borrowing_id,))
            borrowing = self.cursor.fetchone()
            if not borrowing or borrowing['return_date'] is not None:
                return False, "Invalid borrowing or already returned"

            return_date = datetime.now().date()
            fine = 0
            due_date = borrowing['due_date']
            if return_date > due_date:
                fine_days = (return_date - due_date).days
                fine = fine_days * 5  # Example fine: ₹5 per late day

            # Update borrowing
            query = """
            UPDATE borrowings SET return_date = %s, fine = %s WHERE borrowing_id = %s
            """
            self.cursor.execute(query, (return_date, fine, borrowing_id))

            # Increase book availability
            self.cursor.execute("UPDATE books SET available = available + 1 WHERE book_id = %s", (borrowing['book_id'],))
            if fine > 0:
                self.cursor.execute(
                    "INSERT INTO fines (borrowing_id, amount) VALUES (%s, %s)",
                    (borrowing_id, fine)
                )

            self.connection.commit()
            return True, f"Book returned. Fine: ₹{fine}"
        except mysql.connector.Error as err:
            print(f"Error returning book: {err}")
            return False, str(err)
        
    def get_borrowing_by_id(self, borrowing_id):
        query = "SELECT * FROM borrowings WHERE borrowing_id = %s"
        self.cursor.execute(query, (borrowing_id,))
        return self.cursor.fetchone()

    def get_all_borrowings(self):
        query = "SELECT * FROM borrowings ORDER BY issue_date DESC"
        self.cursor.execute(query)
        return self.cursor.fetchall()


if __name__ == "__main__":
    app = wx.App(False)
    frame = LibraryManagementSystemGUI(None, "Library Management System")
    app.MainLoop()