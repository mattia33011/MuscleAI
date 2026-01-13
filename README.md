# Fitness AI Agent System

A comprehensive AI-powered fitness and wellness system built with Google ADK (Agent Development Kit) and LiteLLM, featuring specialized agents for personal training, nutrition planning, and fitness consulting.

## Overview

This project demonstrates a multi-agent AI system that provides personalized fitness and nutrition guidance. It consists of three specialized agents working together to deliver a complete health and wellness experience:

- **Consultant Agent** - Your main point of contact, coordinating between training and nutrition
- **Personal Trainer Agent** - Provides workout plans, exercise guidance, and training schedules
- **Diet Agent** - Creates personalized meal plans and nutritional guidance

## Features

### Consultant Agent
- Welcomes and assesses new clients
- Routes requests to appropriate specialists
- Coordinates training and nutrition plans
- Provides holistic fitness education
- Monitors overall progress
- Keeps clients motivated

### Personal Trainer Agent
- Creates personalized workout schedules
- Provides exercise form and technique guidance
- Tracks sets, reps, and progression
- Designs programs based on:
  - Fitness level (beginner/intermediate/advanced)
  - Goals (muscle gain, weight loss, strength, endurance)
  - Available equipment and time
  - Injuries or limitations

### Diet Agent
- Conducts nutritional assessments
- Creates personalized meal plans with:
  - Caloric and macronutrient targets
  - Detailed meal suggestions
  - Shopping lists and meal prep tips
- Provides nutritional education
- Monitors dietary progress
- Offers sustainable eating strategies

## Architecture

```
┌─────────────────────────────────────┐
│      Consultant (Root Agent)        │
│   - Initial assessment              │
│   - Intelligent routing             │
│   - Progress coordination           │
└───────────┬─────────────────────────┘
            │
            ├─────────────┬─────────────┐
            │             │             │
            ▼             ▼             ▼
    ┌───────────┐  ┌──────────┐  ┌──────────┐
    │  Personal │  │   Diet   │  │ Shared   │
    │  Trainer  │  │  Agent   │  │ Utilities│
    └───────────┘  └──────────┘  └──────────┘
```

## Technology Stack

- **Google ADK** - Agent Development Kit for building AI agents
- **LiteLLM** - Unified interface for multiple LLM providers
- **OpenRouter** - Access to various AI models
- **Python 3.12+** - Programming language
- **python-dotenv** - Environment variable management

## Installation

1. Clone the repository:
```bash
git clone https://github.com/mattia33011/MuscleAI.git
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Create a `.env` file in the project root directory with:
```env
APIKEY=your_openrouter_api_key
BASEURL=https://openrouter.ai/api/v1
```

Get your own OpenRouter API key from [openrouter.ai](https://openrouter.ai)

## Project Structure

```
MuscleAI/
├── consultant/           # Main consultant agent
│   ├── agent.py
│   └── __init.py__
├── personal_trainer/     # Personal trainer agent
│   ├── agent.py
│   └── __init.py__
├── diet_agent/          # Diet/nutrition agent
│   ├── agent.py
│   └── __init.py__
├── shared.py            # Shared utilities (createLLM)
├── requirements.txt     # Python dependencies
├── .env                 # Your .env file
└── README.md
```

## Usage

### Running the Consultant Agent

The consultant agent serves as the entry point for users:

```bash
# Start the ADK web server
adk web
```

## Configuration

### Using Different LLM Models

The system uses OpenRouter with LiteLLM. To change the model, edit `shared.py`:

```python
def createLLM():
    return LiteLlm(
        model="openrouter/xiaomi/mimo-v2-flash:free",  # Change this
        api_key=os.getenv("APIKEY"),
        api_base=os.getenv("BASEURL")
    )
```
You can check the entire model list visiting [OpenRouter](https://openrouter.ai/models) web site

## MVP Demonstration

This is a Minimum Viable Product (MVP) demonstrating the concepts discussed in my Medium article about building multi-agent AI systems.

**Read the full article:**  
[Build AI Agent Teams for Free using ADK and OpenRouter](https://medium.com/@mattia.iaria30/build-ai-agent-teams-for-free-using-adk-and-openrouter-dca386b4db50)

### What This MVP Demonstrates:
- Multi-agent coordination with Google ADK
- Integration with OpenRouter via LiteLLM
- Specialized agent roles with clear responsibilities
- Intelligent request routing
- Comprehensive system prompts for each agent
- Scalable architecture for adding more agents

## Contributing

This is a demonstration project for educational purposes. Feel free to fork and experiment! If you have suggestions or improvements, open an issue or pull request.

## Acknowledgments

- Built with [Google ADK](https://github.com/google/adk)
- Powered by [LiteLLM](https://github.com/BerriAI/litellm)
- Models provided by [OpenRouter](https://openrouter.ai)

## Contact

For questions or feedback about this project or the Medium article, please open an issue.

---

**Note:** This is a demonstration project. Always consult with qualified healthcare professionals for medical advice, nutrition planning, or fitness training.
