# StepCook - Interactive Cooking Assistant

StepCook is an interactive cooking application built with Streamlit that teaches recipes step-by-step, helping users become more confident in the kitchen. The app features guided cooking instructions, progress tracking, AI-powered assistance, and multilingual support.

## 🌟 Features

- **Step-by-Step Instructions**: Clear, guided cooking steps with progress tracking
- **Multilingual Support**: English and Swahili recipe instructions
- **AI Assistant**: Powered by Google Gemini to provide cooking tips and answer questions
- **Progress Tracking**: Track completed recipes and earn achievements
- **Cooking Timer**: Built-in timer for precise cooking
- **Shopping List**: Add ingredients to a shopping list for easy grocery shopping
- **Safety Guidelines**: Comprehensive safety notes for each recipe
- **Learning Modes**: Beginner, Expert, and Safety-First modes
- **Recipe Categories**: Various dishes including eggs, rice, chicken, vegetables, and more

## 📋 Prerequisites

- Python 3.7 or higher
- Google API key for AI features

## 🚀 Installation

1. Clone this repository:
```bash
git clone https://github.com/furahafabiola1-jpg/cooking-process-trainer.git
cd cooking-process-trainer
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install the required dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root directory and add your Google API key:
```
GOOGLE_API_KEY=your_google_api_key_here
```

## 🎮 Usage

Run the application with:
```bash
streamlit run cooking_chatbot_streamlit.py
```

The application will open in your default browser at `http://localhost:8501`.

## 🛠️ Architecture

- `cooking_chatbot_streamlit.py`: Main application entry point
- `ui_views.py`: Contains UI components for menu and step-by-step views
- `recipes.py`: Recipe data and templates
- `state.py`: Session state management
- `genai_client.py`: Google AI API integration
- `model.py`: Legacy model file
- `test_genai.py`: GenAI client test script

## 🤖 AI Integration

StepCook uses Google's Gemini AI model to provide:
- Cooking tips and advice
- Recipe suggestions
- Answering cooking-related questions
- Generating recipe suggestions for dishes not in the database

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Streamlit for the framework
- Google Gemini for AI capabilities
- All contributors who have helped improve the app

## 📞 Support

If you have any questions or issues with the application, feel free to create an issue in the GitHub repository.