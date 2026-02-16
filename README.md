# 📚 Library Management System

A modern, fully-featured Django web application for managing your personal book collection with a beautiful, responsive interface.

## Features

✨ **Complete Book Management**
- Add, view, edit, and delete books
- Track book details (title, author, ISBN, genre, pages, rating, etc.)
- Search and filter books by title, author, or genre

🎨 **Modern UI/UX**
- Beautiful gradient designs with smooth animations
- Responsive design that works on all devices
- Interactive hover effects and transitions
- Icon-based navigation

📊 **Rich Book Information**
- Title, Author, Publisher
- ISBN tracking
- Publication date
- Genre classification (13+ genres)
- Page count
- User ratings (0-5 stars)
- Book descriptions
- Language tracking

🔐 **Secure Administration**
- Django admin panel for advanced management
- Organized book categorization
- Advanced filtering and search

## Project Structure

```
libraryproject/
├── libraryproject/
│   ├── settings.py       # Django settings
│   ├── urls.py          # Main URL configuration
│   ├── wsgi.py          # WSGI configuration
│   └── asgi.py          # ASGI configuration
├── record/
│   ├── models.py        # Book model with 10+ fields
│   ├── views.py         # All view functions (CRUD + search)
│   ├── forms.py         # BookForm with styled widgets
│   ├── urls.py          # App URL patterns
│   ├── admin.py         # Admin panel configuration
│   └── templates/
│       ├── base.html           # Base template with navbar & footer
│       ├── home.html           # Home page with statistics
│       ├── addbook.html        # Add/edit book form
│       ├── viewsbook.html      # Book list with search & actions
│       └── confirm_delete.html # Delete confirmation page
├── manage.py            # Django management script
└── db.sqlite3           # SQLite database
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### 1. Clone or Navigate to Project
```bash
cd "C:\Users\HP\OneDrive\Desktop\haa"
```

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment
**On Windows (PowerShell):**
```bash
.\venv\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**
```bash
venv\Scripts\activate.bat
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install django
```

### 5. Apply Migrations
```bash
python manage.py migrate
```

### 6. Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create your admin account.

### 7. Run Development Server
```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

## Usage

### Home Page
- View library statistics (total books, total pages)
- Quick navigation to add books or view collection
- Feature highlights and how-it-works guide

### Add Book
- Navigate to "Add Book" in the navbar
- Fill in book details:
  - Title (required)
  - Author (required)
  - ISBN (required, 13 digits)
  - Genre (select from 13 options)
  - Publication Date (required)
  - Pages
  - Publisher
  - Language
  - Description
  - Rating (0-5)
- Submit to add to collection

### View Books
- See all books in a beautiful table format
- Search by title, author, or genre
- View book details at a glance
- Edit books by clicking the Edit button
- Delete books by clicking the Delete button

### Edit Book
- Click the Edit button on any book
- Modify any field
- Save changes

### Delete Book
- Click the Delete button on any book
- Confirm deletion on the confirmation page
- Book is permanently removed

### Admin Panel
- Access at: **http://127.0.0.1:8000/admin/**
- Login with your superuser account
- Advanced book management
- Filtering by genre, language, date
- Bulk actions support

## Key Features Explained

### Book Model
The Book model includes:
- **title**: Book title (max 200 chars)
- **author**: Author name (max 100 chars)
- **isbn**: ISBN-13 (13 digits, unique)
- **genre**: 13 genre options
- **published_date**: Publication date
- **pages**: Page count
- **description**: Book description
- **language**: Language (default: English)
- **publisher**: Publisher name
- **rating**: Rating 0-5 (decimal)
- **created_at**: Auto-tracked creation date
- **updated_at**: Auto-tracked update date

### Views
1. **home()** - Display home page with library stats
2. **addbook()** - Handle book creation (GET/POST)
3. **viewbooks()** - Display all books with search/filter
4. **edit_book(pk)** - Edit existing book
5. **delete_book(pk)** - Delete book with confirmation

### Forms
**BookForm** - ModelForm with Bootstrap styling applied to all fields:
- Text inputs
- Date picker
- Number inputs
- Text area for description
- Select dropdown for genre

### Templates
- **base.html** - Base template with responsive navbar, footer, and message display
- **home.html** - Landing page with hero section, stats, and features
- **addbook.html** - Form for adding/editing books with detailed UX
- **viewsbook.html** - Table view with search, filter, and action buttons
- **confirm_delete.html** - Confirmation page before deleting

## CSS & Styling

### Color Scheme
- Primary Gradient: #667eea → #764ba2 (Purple)
- Secondary Gradient: #f093fb → #f5576c (Pink-Red)
- Tertiary Gradient: #4facfe → #00f2fe (Blue-Cyan)

### Animations
- Shimmer effect on hero section
- Bounce animation on icons
- Fade-in animations on text
- Pulse effect on action icons
- Smooth hover transitions
- Slide-down animation for messages

### Responsive Design
- Mobile-first approach
- Breakpoints for tablets and desktop
- Flexible layouts using Bootstrap grid
- Touch-friendly button sizes

## Customization

### Change Colors
Edit the gradient colors in the template `<style>` sections:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Add New Genres
Edit [record/models.py](record/models.py):
```python
GENRE_CHOICES = [
    ('Your Genre', 'Your Genre'),
    # Add more...
]
```

### Modify Database
Always create migrations after model changes:
```bash
python manage.py makemigrations
python manage.py migrate
```

## Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Static Files Issues
```bash
python manage.py collectstatic
```

### Database Issues
```bash
python manage.py migrate --run-syncdb
```

## Performance Tips

- Database indexed on: title, author, genre, isbn
- Paginate large book lists in future updates
- Use database queries efficiently
- Cache frequently accessed data

## Future Enhancements

🎯 Planned Features:
- User authentication and per-user libraries
- Book ratings and reviews
- Reading list categories
- Export to CSV/PDF
- Mobile app integration
- Book recommendations
- Reading statistics
- Wishlist functionality
- Book cover images
- Integration with book APIs (Google Books, Open Library)

## License

This project is open source and available for personal and educational use.

## Support

For issues or questions, check the Django documentation: https://docs.djangoproject.com/

## Author

Created with ❤️ for book lovers

---

**Happy Reading! 📖**
