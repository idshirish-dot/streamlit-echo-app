# 🔄 Echo App

A simple Streamlit application that takes user input and repeats it back with a clean, modern interface.

## Features

- ✨ Clean and responsive user interface
- 🔄 Simple echo functionality
- 📊 Character count display
- 📱 Mobile-friendly design
- 🎨 Modern styling with emojis and icons

## Local Development

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd streamlit-echo-app
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Open your browser and navigate to `http://localhost:8501`

## Deployment on Streamlit Cloud

### Step 1: Push to GitHub

1. Create a new repository on GitHub
2. Push your code to the repository:
```bash
git init
git add .
git commit -m "Initial commit: Echo app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository and branch
5. Set the main file path to `app.py`
6. Click "Deploy!"

### Step 3: Access Your App

Once deployed, your app will be available at:
`https://YOUR_APP_NAME.streamlit.app`

## Project Structure

```
streamlit-echo-app/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## How It Works

The app uses Streamlit's simple API to:
1. Display a text input field
2. Capture user input
3. Echo the input back with styling
4. Show additional information like character count

## Customization

You can easily customize the app by:
- Modifying the page title and icon in `st.set_page_config()`
- Changing the styling and colors
- Adding more features like text formatting options
- Implementing additional input validation

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

---

Made with ❤️ using [Streamlit](https://streamlit.io)
