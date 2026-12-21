from prompt_toolkit.completion import Completer, Completion

class ShellCompleter(Completer):
    def get_completions(self, document, complete_event):

        if not complete_event.completion_requested:
            return

        text = document.text_before_cursor
        words = text.split()

        if words and words[-1].startswith("@") and not text[-1].isspace():
            from .functions import Functions

            current = words[-1]
            for tag in Functions.load_tags():
                if tag.startswith(current):
                    yield Completion(tag + " ", start_position=-len(current))
            return

        from .commands_list import COMMANDS

        if not words:
            for cmd in COMMANDS:
                yield Completion(cmd + " ", start_position=0)
            return

        if len(words) == 1 and not text.endswith(" "):
            current = words[0]
            for cmd in COMMANDS:
                if cmd.startswith(current):
                    yield Completion(cmd + " ", start_position=-len(current))
            return

        return
