#!/usr/bin/env python3
"""
Chat with PostgreSQL Database using LlamaIndex and OpenRouter
A natural language interface to query your database using LLMs
"""

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from llama_index.core import SQLDatabase, Settings
from llama_index.core.query_engine import NLSQLTableQueryEngine
from llama_index.llms.openrouter import OpenRouter
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

def load_config():
    """Load configuration from environment variables"""
    load_dotenv()

    config = {
        'api_key': os.getenv('OPENROUTER_API_KEY'),
        'db_host': os.getenv('DB_HOST', 'localhost'),
        'db_port': os.getenv('DB_PORT', '5432'),
        'db_name': os.getenv('DB_NAME', 'chatdb'),
        'db_user': os.getenv('DB_USER', 'postgres'),
        'db_password': os.getenv('DB_PASSWORD', 'example'),
    }

    if not config['api_key']:
        raise ValueError("OPENROUTER_API_KEY not found. Please copy .env.example to .env and add your API key.")

    return config

def create_db_connection(config):
    """Create database connection"""
    connection_string = (
        f"postgresql://{config['db_user']}:{config['db_password']}@"
        f"{config['db_host']}:{config['db_port']}/{config['db_name']}"
    )

    engine = create_engine(connection_string)

    # Test connection
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        print(" Successfully connected to PostgreSQL database")
    except Exception as e:
        print(f" Failed to connect to database: {e}")
        raise

    return engine

def setup_llm_and_embeddings(api_key):
    """Setup LLM with OpenRouter and local embeddings"""
    llm = OpenRouter(
        api_key=api_key,
        model="meta-llama/llama-3.2-3b-instruct:free",  # Free model
        max_tokens=1024,
    )

    embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
    # Set global LLM
    Settings.llm = llm
    Settings.embed_model = embed_model

    

    # Configure local embeddings
    embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
    Settings.embed_model = embed_model
    print(" LLM configured with OpenRouter (meta-llama/llama-3.2-3b-instruct:free)")

    return llm

def create_query_engine(engine):
    """Create SQL query engine with LlamaIndex"""
    # Wrap SQLAlchemy engine with LlamaIndex SQLDatabase
    sql_database = SQLDatabase(engine)

    # Create natural language to SQL query engine
    query_engine = NLSQLTableQueryEngine(
        sql_database=sql_database,
        tables=["students", "courses", "enrollments", "student_grades", "student_gpa"],
    )

    print(" Query engine initialized")
    print("\nAvailable tables:")
    print("  - students: Student information")
    print("  - courses: Course catalog")
    print("  - enrollments: Student course enrollments")
    print("  - student_grades: View of student grades by course")
    print("  - student_gpa: View of student GPAs")

    return query_engine

def print_welcome():
    """Print welcome message"""
    print("\n" + "="*60)
    print("Chat with PostgreSQL Database using LLMs")
    print("="*60)
    print("\nAsk questions about your database in natural language!")
    print("\nExample questions:")
    print("What is the average GPA of all students?")
    print("List all students enrolled in Computer Science")
    print("Who has the highest GPA?")
    print("How many courses is each student taking?")
    print("Show me all courses in the Science department")
    print("\nType 'quit' or 'exit' to end the session")
    print("="*60 + "\n")

def main():
    """Main application loop"""
    try:
        # Load configuration
        config = load_config()

        # Setup database connection
        engine = create_db_connection(config)

        # Setup LLM
        setup_llm_and_embeddings(config['api_key'])

        # Create query engine
        query_engine = create_query_engine(engine)

        # Print welcome message
        print_welcome()

        # Main query loop
        while True:
            try:
                # Get user question
                question = input("\n=� Your question: ").strip()

                # Check for exit commands
                if question.lower() in ['quit', 'exit', 'q']:
                    print("\nGoodbye! =K")
                    break

                # Skip empty questions
                if not question:
                    continue

                # Query the database
                print("\n> Thinking...")
                response = query_engine.query(question)

                # Display results
                print("\n=� Answer:")
                print(response.response)

                # Display the generated SQL query
                if hasattr(response, 'metadata') and response.metadata:
                    sql_query = response.metadata.get('sql_query', '')
                    if sql_query:
                        print("\n=Generated SQL:")
                        print(sql_query)

            except KeyboardInterrupt:
                print("\n\nGoodbye! =K")
                break
            except Exception as e:
                print(f"\nL Error processing question: {e}")
                continue

    except Exception as e:
        print(f"\nL Fatal error: {e}")
        return 1

    return 0

if __name__ == "__main__":
    exit(main())
