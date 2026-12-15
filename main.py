"""
Marvellous SmartHire AI Agent
Project Name : AI Mock Interview Agent
Description  : Text-based AI mock interview application.
"""

from questions import questions
from interview_agent import MockInterviewAgent
from report_generator import save_report


def print_header():
    print("=" * 70)
    print("                 Marvellous Infosystems")
    print("                  AI Mock Interview Agent")
    print("                      Text Based Version")
    print("=" * 70)


def show_menu():
    print("\nSelect Interview Mode:")
    print("1. Start Full Interview")
    print("2. Start Topic-wise Interview")
    print("3. Exit")


def get_available_topics():
    """Return unique topics from the question bank."""
    topics = []
    for item in questions:
        if item["topic"] not in topics:
            topics.append(item["topic"])
    return topics


def start_interview(agent, selected_questions):
    """Ask the selected questions and evaluate the student's answers."""
    for index, item in enumerate(selected_questions, start=1):
        topic = item["topic"]
        question = item["question"]

        print("\n" + "=" * 70)
        print(f"Question {index}")
        print("Topic    :", topic)
        print("Question :", question)
        print("=" * 70)

        answer = input("\nEnter your answer:\n").strip()
        if not answer:
            answer = "Student did not provide any answer."

        print("\nEvaluating your answer using LLM...")
        print("Please wait while the AI Interview Agent analyzes your response.")

        evaluation = agent.evaluate_answer(topic, question, answer)

        print("\nEvaluation Result:")
        print("-" * 70)
        print(evaluation)
        print("-" * 70)

        choice = input("\nDo you want to continue? yes/no: ").strip().lower()
        if choice != "yes":
            break


def main():
    print_header()
    print("\nWelcome to Marvellous SmartHire AI Mock Interview Agent.")
    print("This system evaluates technical answers using an LLM.\n")

    student_name = input("Enter student name: ").strip()
    if not student_name:
        student_name = "Student"

    agent = MockInterviewAgent(student_name)

    print(f"\nWelcome {student_name} to the AI Mock Interview.")
    print("Your technical answers will be evaluated using an LLM.")

    while True:
        show_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            start_interview(agent, questions)

            report = agent.generate_final_report()
            print(report)
            filename = save_report(student_name, report)

            print("\nInterview completed.")
            print("Report saved at:", filename)
            break

        elif choice == "2":
            topics = get_available_topics()
            print("\nAvailable Topics:")
            for index, topic in enumerate(topics, start=1):
                print(f"{index}. {topic}")

            try:
                topic_choice = int(input("\nSelect topic number: "))
                if not 1 <= topic_choice <= len(topics):
                    print("\nInvalid topic number. Please try again.")
                    continue

                selected_topic = topics[topic_choice - 1]
                selected_questions = [
                    item for item in questions
                    if item["topic"] == selected_topic
                ]

                print(f"\nYou selected topic: {selected_topic}")
                start_interview(agent, selected_questions)

                report = agent.generate_final_report()
                print(report)
                filename = save_report(student_name, report)

                print("\nInterview completed.")
                print("Report saved at:", filename)
                break

            except ValueError:
                print("\nInvalid input. Please enter a valid number.")

        elif choice == "3":
            print("\nThank you for using SmartHire AI Mock Interview Agent.")
            print("Keep learning, keep practicing!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
