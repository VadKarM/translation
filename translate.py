from dict_of_letters import dict_of_letters

class Translate:

    def translate(self, text):

        proposal_translate = [dict_of_letters[word] for word in text if word in dict_of_letters]
        return ''.join(proposal_translate)
