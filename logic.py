from PyQt6.QtWidgets import *
from gui import *
from Card import Card as Card
import os.path, csv

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        #Disables adding or deleting of cards, as well as saving decklist, until a file is created or opened
        self.addCard.setEnabled(False)
        self.deleteCard.setEnabled(False)
        self.saveDeck.setEnabled(False)

        #Assigns buttons to respective functions
        self.saveDeck.clicked.connect(lambda: self.save_deck())
        self.newDeck.clicked.connect(lambda: self.new_deck())
        self.loadDeck.clicked.connect(lambda: self.load_deck())
        self.addCard.clicked.connect(lambda: self.add_card())
        self.deleteCard.clicked.connect(lambda: self.delete_card())

    #Empty list for decklist
    decklist = []
    #Establishes working directory for creating, loading, and saving files
    file_string = ''
    wdir = os.path.realpath('Decks')


    def add_card(self):
        """
        Adds card to decklist using Card object with information pulled from name_input, type_input, manaCost_input.
        Adds multiple based on number selected with add1card, add2card, add3card, add4card
        """
        try:
            n = 0
            canAdd = True

            if self.add1card.isChecked():
                n = 1
            elif self.add2card.isChecked():
                n = 2
            elif self.add3card.isChecked():
                n = 3
            elif self.add4card.isChecked():
                n = 4
            else:
                canAdd = False
                raise ValueError

            if canAdd:
                for i in range(n):
                    new_card = Card(self.nameInput.text().strip(),self.typeInput.text().strip(),self.manaCost_input.text().strip().upper())
                    self.decklist.append(new_card)
                self.clear_fields()
                self.show_list()
        except ValueError:
            self.errorLabel.setText("Please select how many cards you want to add.")

    def show_list(self):
        """
        Displays current decklist to display label.
        If there are no cards in the deck, it displays nothing.
        """
        for card in self.decklist:
            card_name, card_type, card_cost = str(card).split(";")
            self.deckView.addItem(f'{card_name:<45}{card_type:<50}{card_cost}')


    def new_deck(self):
        """
        Takes user input as string, and determines whether that file already exists in the working directory or not.
        If file already exists, it prompts an error message and doesn't allow application usage until
        valid, unique file name is entered.
        self.file_string = Text from input box with extension added, for save_deck method
        self.new_file = Boolean flag for save_deck method
        """
        self.clear_view()
        try:
            if self.fileInput.text() == "":
                raise ValueError
            elif os.path.isfile(f'{self.wdir}/{self.fileInput.text().strip()}.csv'):
                raise NameError
            else:
                self.file_string = self.fileInput.text().strip() + ".csv"
                self.decklist = []
                self.enable_buttons()
                self.clear_fields()
        except ValueError:
            self.errorLabel.setText("Please enter a valid file name.")
        except NameError:
            self.errorLabel.setText("That file already exists!")

    def load_deck(self):
        """
        Takes user input as string, and determines whether that file exists in the working directory or not.
        If file doesn't exist, it prompts an error message doesn't allow application usage until valid,
        existing file name is entered.
        Then calls open_deck() method to read the .csv and recreate the decklist list, further calling show_list() to display the decklist.
        self.file_string = Text from input box with extension added, for save_deck method
        self.loaded_file = Boolean flag for save_deck method
        """
        try:
            if self.fileInput.text() == "":
                raise ValueError
            elif os.path.isfile(f'{self.wdir}/{self.fileInput.text().strip()}.csv'):
                self.file_string = self.fileInput.text().strip() + ".csv"
                self.clear_fields()
                self.open_deck()
                self.enable_buttons()
            else:
                raise NameError
        except ValueError:
            self.errorLabel.setText("Please enter a valid file name.")
        except NameError:
            self.errorLabel.setText("That file doesn't exist!")

    def save_deck(self):
        """
        Method to catch errors thrown by write_file() method.
        :return:
        """
        try:
            self.write_file()
        except:
            self.errorLabel.setText("No file to save to. Please select 'New Deck' or 'Load Deck.'")

    def write_file(self):
        """
        Method for deconstructing decklist objects into string values to be saved into the designated, existing .csv file.
        :return:
        """
        with open(f'{self.wdir}/{self.file_string}', 'w', newline='') as out_file:
            output_csv = csv.writer(out_file)
            for card in self.decklist:
                c_name, c_type, c_cost = str(card).split(';')
                output_csv.writerow([c_name.strip(), c_type.strip(), c_cost.strip()])
        self.save_label.setText('Deck saved!')

    def open_deck(self):
        """
        Method for reconstructing data from .csv into Card objects that are then saved into the temporary decklist.
        Additionally clears the decklist viewer and decklist list from any previous display.
        :return:
        """
        self.decklist = []
        with open(f'{self.wdir}/{self.file_string}', 'r') as in_file:
            input_csv = csv.reader(in_file)
            for line in input_csv:
                new_card = Card(line[0], line[1], line[2])
                self.decklist.append(new_card)
        self.save_label.setText('Deck loaded!')
        self.clear_view()
        self.show_list()

    def enable_buttons(self):
        """
        Method for enabling the 'Add Card', 'Delete Card', and 'Save Deck' buttons (and thereby their methods).
        Used by new_deck() and load_deck() after input file name is checked.
        """
        self.addCard.setEnabled(True)
        self.deleteCard.setEnabled(True)
        self.saveDeck.setEnabled(True)

    def clear_fields(self):
        """
        Clears input fields after one or more cards are added to the decklist.
        Used by add_card() method after card(s) has been added to decklist.
        """
        self.fileInput.clear()
        self.nameInput.clear()
        self.manaCost_input.clear()
        self.typeInput.clear()
        self.save_label.clear()
        self.errorLabel.clear()

    def delete_card(self):
        """
        Takes input from the QListWidget to remove the card selected in the UI from the decklist.
        :return:
        """
        self.deckView.takeItem(self.deckView.currentRow())
        self.decklist.pop(self.deckView.currentRow())

    def clear_view(self):
        """
        Clears decklist viewer of items.
        :return:
        """
        if self.deckView.count() > 0:
            print(self.deckView.count())
            for i in range(self.deckView.count()):
                self.deckView.takeItem(0)