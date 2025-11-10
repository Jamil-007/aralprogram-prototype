# Chat with PostgreSQL Database using LLMs

A Python application that allows you to query a PostgreSQL database using natural language, powered by LlamaIndex and OpenRouter's free LLM models.

## Features

- Natural language to SQL query translation
- PostgreSQL database integration via Docker
- LlamaIndex for LLM orchestration
- Free LLM model from OpenRouter (meta-llama/llama-3.2-3b-instruct)
- Sample school database with students, courses, and enrollments
- Adminer web interface for database management

## Prerequisites

- Python 3.8 or higher
- Docker and Docker Compose
- OpenRouter API key (free at [openrouter.ai](https://openrouter.ai/))

## Setup Instructions

### 1. Clone or navigate to the project directory

```bash
cd chatwithdb
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your OpenRouter API key
# Get a free API key at: https://openrouter.ai/
```

Edit the `.env` file:
```
OPENROUTER_API_KEY=your_actual_api_key_here
```

### 5. Start the PostgreSQL database

```bash
# Start database in background
docker compose up -d

# Check if database is running
docker compose ps
```

The database will be initialized with sample data automatically.

### 6. Run the application

```bash
python main.py
```

## Usage

Once the application starts, you can ask questions in natural language:

```
💬 Your question: What is the average GPA of all students?

💬 Your question: List all students enrolled in Computer Science

💬 Your question: Who has the highest GPA?

💬 Your question: How many courses is each student taking?

💬 Your question: Show me all courses in the Science department
```

Type `quit`, `exit`, or press `Ctrl+C` to exit.

## Database Schema

The sample database includes:

### Tables
- **students**: Student information (name, email, grade level, etc.)
- **courses**: Course catalog (name, code, credits, department)
- **enrollments**: Student course enrollments with grades

### Views
- **student_grades**: Combined view of students, courses, and grades
- **student_gpa**: Calculated GPA for each student

## Database Management

Access the Adminer web interface at [http://localhost:8080](http://localhost:8080)

**Login credentials:**
- System: `PostgreSQL`
- Server: `db`
- Username: `postgres`
- Password: `example`
- Database: `chatdb`

## Project Structure

```
chatwithdb/
├── main.py              # Main application
├── requirements.txt     # Python dependencies
├── compose.yaml         # Docker Compose configuration
├── init.sql            # Database initialization script
├── .env.example        # Environment variables template
├── .env                # Your environment variables (create this)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Troubleshooting

### Database connection errors

```bash
# Check if database is running
docker compose ps

# View database logs
docker compose logs db

# Restart database
docker compose restart db
```

### LLM API errors

- Verify your OpenRouter API key is correct in `.env`
- Check your API quota at [openrouter.ai](https://openrouter.ai/)
- The free model has usage limits

### Install errors

```bash
# On macOS, if psycopg2 installation fails:
brew install postgresql

# On Ubuntu/Debian:
sudo apt-get install libpq-dev python3-dev
```

## Stopping the Application

```bash
# Stop the database
docker compose down

# Stop and remove all data
docker compose down -v
```

## Customization

### Using a different LLM model

Edit `main.py` and change the model in the `setup_llm()` function:

```python
llm = OpenRouter(
    api_key=api_key,
    model="meta-llama/llama-3.2-3b-instruct:free",  # Change this
    max_tokens=1024,
)
```

See available models at [OpenRouter Models](https://openrouter.ai/models)

### Adding your own data

Edit `init.sql` to add your own tables and data, then restart the database:

```bash
docker compose down -v
docker compose up -d
```

## License

This project is open source and available for educational purposes.

## Resources

- [LlamaIndex Documentation](https://docs.llamaindex.ai/)
- [OpenRouter API](https://openrouter.ai/docs)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
