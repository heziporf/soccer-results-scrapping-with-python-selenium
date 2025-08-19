# ⚽ Soccer Results Scrapping - AdamChoi Data Extractor

A Python Selenium-based automation tool for extracting football match data from [adamchoi.co.uk](https://www.adamchoi.co.uk/overs/detailed). Extract specific team match results with clean CSV output.

## 🚀 Features

- **Team-Specific Extraction** - Extract matches for any specific team
- **Multiple Leagues Support** - Premier League, Championship, and more
- **Clean CSV Export** - Organized data with date, home team, score, away team
- **Smart Error Handling** - Shows available teams if team not found
- **Screenshot on Failure** - Automatic screenshots when tests fail
- **Allure Reporting** - Beautiful test reports

## 📁 Project Structure

```
Soccer_results_scrapping/
├── configuration/
│   └── data.json              # Environment settings
├── exported_data/             # CSV output files
├── page_objects/
│   └── adamchoi_page.py      # Page object elements
├── screenshots/               # Failure screenshots
├── test_cases/
│   ├── conftest.py           # Pytest configuration
│   └── test_extraction.py    # Main test
├── utilities/
│   ├── common_ops.py         # Helper functions
│   └── manage_pages.py       # Page management
├── workflows/
│   └── adamchoi_flows.py     # Business logic
├── extensions/
│   ├── ui_actions.py         # UI interactions
│   └── verifications.py     # Test verifications
├── requirements.txt          # Dependencies
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- Chrome browser (latest version)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/soccer-results-scrapping.git
   cd soccer-results-scrapping
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate virtual environment**
   ```bash
   # Windows
   .venv\Scripts\activate
   
   # macOS/Linux
   source .venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Usage

### Run Team-Specific Extraction

```bash
pytest test_cases/test_extraction.py::TestAdamChoiExtraction::test_extract_team_data -v
```

### Customize Team/League in Test

Edit `test_extraction.py`:

```python
def test_extract_team_data(self):
    # Change these parameters:
    data = AdamChoiFlows.extract_team_specific_data(
        "England",          # Country
        "Premier League",   # League 
        "2024/2025",       # Season
        "Arsenal"          # Team name
    )
```

### Available Options

**Countries**: England, Spain, Germany, Italy, France...

**England Leagues**: 
- Premier League
- Championship  
- League One
- League Two

**Teams** (examples):
- **Premier League**: Arsenal, Chelsea, Liverpool, Man City, Man United...
- **Championship**: Blackburn, Leeds, Leicester, Burnley...

## 📊 Output

Data is exported as CSV files in `exported_data/` folder:

```csv
date,home_team,score,away_team
03-05-2025,Sheffield United,1 - 1,Blackburn
26-04-2025,Blackburn,2 - 1,Watford
21-04-2025,Sunderland,0 - 1,Blackburn
```

## 🧪 Configuration

### Environment Settings (`configuration/data.json`)

```json
{
  "environment": {
    "wait_time": 8,
    "base_url": "https://www.adamchoi.co.uk/overs/detailed",
    "export_path": "./exported_data/",
    "screenshot_path": "./screenshots/"
  }
}
```

## 📈 Reporting

Generate Allure reports:

```bash
# Install Allure (Windows)
pip install allure-pytest

# Run tests with Allure
pytest --alluredir=allure-results

# Generate and open report
allure serve allure-results
```

## 🛡️ Error Handling

The tool provides helpful error messages:

```
❌ Team 'InvalidTeam' not found! 
Available teams: Arsenal, Chelsea, Liverpool, Man City...
```

```
❌ This data is only supported for Premium users. 
Please upgrade your account or try a different league.
```

## 🔧 Troubleshooting

### Common Issues

1. **ChromeDriver Issues**
   - Tool auto-downloads correct ChromeDriver version
   - Ensure Chrome browser is updated

2. **Team Not Found**
   - Check exact spelling (case-sensitive)
   - Run test to see available teams list

3. **Premium League Restriction**
   - Some leagues require premium access
   - Try different leagues (Premier League works)

### Debug Mode

Enable debug output by checking console logs during test execution.

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📝 License

This project is for educational purposes. Please respect the website's terms of service.

## 🙏 Acknowledgments

- Data source: [adamchoi.co.uk](https://www.adamchoi.co.uk)
- Built with Selenium WebDriver
- Uses pytest testing framework

---

⭐ **Star this repository if it helped you!**