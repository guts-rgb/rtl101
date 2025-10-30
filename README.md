# RT-LAB MATLAB Web Application

## Python 2.6.4 Compatible Version

**Target Environment:**

- Windows 8.1
- Python 2.6.4
- RT-LAB v11.0.8.13
- MATLAB R2012b

## Features

- ✅ User authentication (Login/Logout)
- ✅ Dashboard with file management
- ✅ MATLAB .m file upload
- ✅ File validation and syntax checking
- ✅ RT-LAB integration (Load, Build, Start/Stop, Reset)
- ✅ Python 2.6.4 compatible
- ✅ Offline installation support

## Quick Start

### 1. Install Dependencies (Offline)

See `OFFLINE_INSTALLATION.md` for detailed instructions.

```bash
# Install from pre-downloaded .whl files
cd dependencies
py -2.6 -m pip install --no-index --find-links=. -r requirements.txt
```

### 2. Initialize Database

```bash
py -2.6 init_db.py
```

### 3. Run Application

```bash
py -2.6 app.py
```

### 4. Access Application

Open browser: `http://localhost:5000`

Default credentials:

- Username: `admin`
- Password: `admin123`

## Project Structure

```
project-t2/
├── app.py                  # Main application entry point
├── config.py               # Configuration settings
├── init_db.py              # Database initialization
├── requirements.txt        # Python 2.6 compatible dependencies
├── OFFLINE_INSTALLATION.md # Offline setup guide
├── models/
│   ├── __init__.py
│   ├── user.py            # User model
│   └── upload.py          # Upload tracking model
├── routes/
│   ├── __init__.py
│   ├── auth.py            # Authentication routes
│   ├── dashboard.py       # Dashboard routes
│   └── rtlab.py           # RT-LAB execution routes
├── utils/
│   ├── __init__.py
│   ├── auth_utils.py      # Authentication utilities
│   ├── db.py              # Database helper
│   ├── matlab_validator.py # .m file validator
│   └── rtlab_wrapper.py   # RT-LAB API wrapper
├── static/
│   ├── css/
│   │   └── style.css      # Application styles
│   └── js/
│       └── main.js        # Client-side scripts
├── templates/
│   ├── base.html          # Base template
│   ├── login.html         # Login page
│   ├── dashboard.html     # Dashboard
│   ├── upload.html        # File upload
│   ├── validate.html      # Validation results
│   └── execute.html       # RT-LAB execution
├── uploads/               # User uploaded files
├── results/               # Execution results
└── instance/              # Database and instance files
    └── app.db
```

## RT-LAB Operations

- **Load**: Load model into RT-LAB
- **Build**: Compile and build the model
- **Start**: Start real-time simulation
- **Stop**: Stop running simulation
- **Reset**: Reset simulation state

## Security Notes

- Change default admin password immediately
- Use secure SECRET_KEY in production
- Store database in secure location
- Validate all user inputs

## Troubleshooting

See `TROUBLESHOOTING.md` for common issues and solutions.

## License

Internal Use Only
