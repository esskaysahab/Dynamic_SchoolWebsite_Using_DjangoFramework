# Excellence Academy - School Website


## Features

### 🏫 Core Features
- **Dynamic Homepage** with customizable content
- **About Us** section with faculty and achievements
- **News & Articles** with categories and search
- **Events Management** with registration system
- **Course Catalog** with departments, programs, and schedules
- **Photo Gallery** with albums and videos
- **Document Management** for downloads
- **Contact Forms** and FAQ system
- **Newsletter Subscription**

### 🎨 Design Features
- **Modern UI** with Bootstrap 5
- **Responsive Design** for all devices
- **Professional Color Scheme**
- **Font Awesome Icons**
- **Google Fonts Integration**

### 🔧 Technical Features
- **Django 4.2** with latest features
- **Rich Text Editor** (CKEditor)
- **Image Management** with Pillow
- **Search Functionality** across all content
- **Admin Interface** for easy content management
- **SEO-Friendly URLs**
- **Form Validation** and error handling

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd schoolwebsite
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

python manage.py makemigrations
python manage.py migrate

## Admin Interface

Access the admin panel at `py`

### Key Admin Features:
- **Site Settings**: Configure school information, social media links
- **Homepage Content**: Customize hero section, statistics, about content
- **News Management**: Create articles, categories, announcements
- **Events**: Manage events, categories, registrations
- **Courses**: Add departments, programs, courses, schedules
- **Gallery**: Upload photos, videos, documents
- **Contact**: Manage contact forms, FAQs, newsletter subscriptions

## Project Structure

```
schoolwebsite/
├── manage.py
├── requirements.txt
├── README.md
├── schoolwebsite/          # Main project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── core/                   # Core app (homepage, about, faculty)
├── news/                   # News and articles
├── events/                 # Events and calendar
├── courses/                # Academic programs and courses
├── gallery/                # Photo gallery and documents
├── contact/                # Contact forms and FAQ
├── templates/              # HTML templates
├── static/                 # Static files (CSS, JS, images)
└── media/                  # User-uploaded files
```

## Apps Overview

### Core App
- Homepage with dynamic content
- About page with school information
- Faculty directory
- Achievements showcase
- Testimonials

### News App
- Article management with categories
- Rich text editor for content
- Search functionality
- Announcements system

### Events App
- Event creation and management
- Event categories with colors
- Registration system
- Academic calendar

### Courses App
- Department management
- Program/degree offerings
- Course catalog with schedules
- Faculty assignment to courses

### Gallery App
- Photo albums
- Video management
- Document downloads
- Search and filtering

### Contact App
- Contact form submissions
- Newsletter subscriptions
- FAQ management
- Department contact information

## Customization

### Colors and Styling
Edit the CSS variables in `templates/base.html`:
```css
:root {
    --primary-color: #1e3a8a;
    --secondary-color: #f59e0b;
    --accent-color: #10b981;
    --text-dark: #1f2937;
    --text-light: #6b7280;
    --bg-light: #f9fafb;
}
```

### School Information
Update school details in the admin panel:
1. Go to Admin → Site Settings
2. Update school name, description, contact info
3. Add social media links

### Content Management
- **Homepage**: Edit hero content, statistics, about section
- **News**: Create articles with categories and tags
- **Events**: Add upcoming events with registration
- **Courses**: Set up departments, programs, and courses
- **Gallery**: Upload photos and videos
- **Contact**: Manage FAQs and contact information

## Deployment

### Production Settings
1. Update `settings.py`:
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['your-domain.com']
   ```

2. Set up a production database (PostgreSQL recommended)

STATIC_ROOT = BASE_DIR / 'staticfiles'

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support or questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

## Acknowledgments

- Django Framework
- Bootstrap 5
- Font Awesome
- CKEditor
- All contributors and users

---

**Built with ❤️ for educational institutions** 