# window.py
#
# Copyright 2026 forklore
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later

from gi.repository import Adw, Gtk

from .database import search_words, random_word


@Gtk.Template(resource_path="/com/github/forklore/Lexicon/window.ui")
class LexiconWindow(Adw.ApplicationWindow):
    __gtype_name__ = "LexiconWindow"

    random_word_label = Gtk.Template.Child()
    random_pos_label = Gtk.Template.Child()
    random_definition_label = Gtk.Template.Child()

    search_entry = Gtk.Template.Child()
    content_stack = Gtk.Template.Child()
    suggestion_list = Gtk.Template.Child()
    

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.show_random_word()
        self.search_entry.connect("search-changed", self.on_search_changed)
        self.search_entry.connect("activate", self.on_search_activate)
        self.search_entry.connect("stop-search", self.on_stop_search)

    def show_random_word(self):
        random_word_data = random_word()

        if not random_word_data:
            return

        word, part_of_speech, definition = random_word_data
        word = word.title()
        definition = definition.capitalize()


        self.random_word_label.set_text(word)
        self.random_pos_label.set_text(part_of_speech.title())
        self.random_definition_label.set_text(definition)

        self.random_pos_label.set_css_classes([
            "pos-label",
            part_of_speech.replace(" ", "-"),
        ])

    def on_search_changed(self, entry):
        search_text = entry.get_text().strip().lower()

        if not search_text:
            self.suggestion_list.remove_all()
            self.content_stack.set_visible_child_name("idle")
            return

        matches = search_words(search_text, limit=5)

        self.suggestion_list.remove_all()

        if not matches:
            self.content_stack.set_visible_child_name("empty")
            return

        for word, part_of_speech in matches:
            row = Adw.ActionRow(title=word, activatable=True, selectable=True)
            pos_label = Gtk.Label(label=part_of_speech)
            pos_label.add_css_class("pos-label")
            pos_label.add_css_class(part_of_speech.replace(" ", "-"))
            row.add_suffix(pos_label)
            # row.add_suffix(Gtk.Image.new_from_icon_name("go-next-symbolic"))
            row.connect("activated", self.on_suggestion_activated)
            self.suggestion_list.append(row)

        self.content_stack.set_visible_child_name("results")

    def on_suggestion_activated(self, row):
        word = row.get_title()
        self.open_word(word)

    def on_search_activate(self, entry):
        search_text = entry.get_text().strip()
        if not search_text:
            return
        self.open_word(search_text)

    def on_stop_search(self, entry):
        entry.set_text("")

    def open_word(self, word):
        print(f"Selected word: {word}")
