import os

from dotenv import load_dotenv

load_dotenv()

def main():
    print("Hello from learninglangchain!")
    os.environ("OPENAI_API_KEY") = load_dotenv()

if __name__ == "__main__":
    main()
