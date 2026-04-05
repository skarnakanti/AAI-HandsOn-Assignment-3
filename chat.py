from django.core.management.base import BaseCommand
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

class Command(BaseCommand):
    help = 'Starts a terminal-based chat with the ChatterBot engine.'

    def handle(self, *args, **kwargs):
        bot = ChatBot('TerminalBot')

        self.stdout.write("Training the bot. Please wait...")
        trainer = ChatterBotCorpusTrainer(bot)
        trainer.train(
            "chatterbot.corpus.english.greetings",
            "chatterbot.corpus.english.conversations"
        )
        self.stdout.write(self.style.SUCCESS("Training complete!"))
        self.stdout.write("-" * 40)

        while True:
            try:
                user_input = input("user: ")
                
                if user_input.lower() in ['quit', 'exit']:
                    self.stdout.write("bot: Goodbye!")
                    break

                bot_response = bot.get_response(user_input)
                print(f"bot: {bot_response}")

            except (KeyboardInterrupt, EOFError, SystemExit):
                self.stdout.write("\nExiting chat. Goodbye!")
                break