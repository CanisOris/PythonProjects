# PythonProjects

A repository for Python coursework and practice projects from The Tech Academy.

## Getting started

Install Git and Python 3, then clone the repository:

```sh
git clone https://github.com/CanisOris/PythonProjects.git
cd PythonProjects
```

## Projects

The following sections describe every existing top-level project folder not excluded by Git's ignore rules. Some exercises are still in progress.

Start with the [main help index](https://canisoris.github.io/PythonProjects/) or the [help table of contents](https://canisoris.github.io/PythonProjects/MyRef/) for reference material and environment setup. Individual exercises have different dependencies, Python versions, and working-directory assumptions.

### Assignments

General coursework assignments, including encapsulation, budgeting, and introductory exercises.

- [EncapAssi.py](Assignments/EncapAssi.py): a gumball-machine class using private state and a property.
- [Budget.py](Assignments/Budget.py): calculates bill totals and formats the result.
- Other files are assignment exercises and placeholders at varying stages of completion.

### Challenges

Short exercises covering variables, collections, loops, functions, modules, input, and error handling.

- [DicChal.py](Challenges/DicChal.py) and [personalityTypes.py](Challenges/personalityTypes.py): dictionary operations and example data.
- [operatorsChal.py](Challenges/operatorsChal.py), [ForLoopChal.py](Challenges/ForLoopChal.py), and [whileLoopChal.py](Challenges/whileLoopChal.py): operators and loop control.
- [funcChal.py](Challenges/funcChal.py), [lambdaChal.py](Challenges/lambdaChal.py), and [ErrrorHand.py](Challenges/ErrrorHand.py): functions, lambdas, and exception handling.

### ClassWork

Object-oriented programming practice with classes, instance attributes, inheritance, and polymorphism.

- [createClass.py](ClassWork/createClass.py): personality profiles, methods, and string representations.
- [InherSubAssignment.py](ClassWork/InherSubAssignment.py) and [bots.py](ClassWork/bots.py): parent and child classes.
- [PolymorphismAssi.py](ClassWork/PolymorphismAssi.py): strategy subclasses implementing the same method differently.

### Django

Django web coursework with models, migrations, administration, templates, and project configuration.

- [BlueBirdBanking](Django/BlueBirdBanking/): a checkbook application with accounts, transactions, forms, and balance-sheet templates. Start with its [manage.py](Django/BlueBirdBanking/manage.py).
- [DjangoUniversity](Django/DjangoUniversity/): university coursework containing campus and course models, including the nested [Classes project](Django/DjangoUniversity/Classes/).
- [DjangoStack.html](MyRef/DjangoStack.html) covers modern setup and the Python 3.7.9 / Django 2.0.7 training environment.

### DunderPlunder

Practice with special names, imports, and module execution.

- [app.py](DunderPlunder/app.py) and [app2.py](DunderPlunder/app2.py): demonstrate imports, __name__, and the main-module guard.
- DunMag.py contains introductory notes; MyAssiDunderM.py is an empty assignment placeholder.
- [Dunder.html](MyRef/Dunder.html) provides the special-method reference.

### FileAutomationTk

A Tkinter file-transfer application with source and destination selectors and filters for files created or modified within the last 24 hours.

- [file_transfer.py](FileAutomationTk/file_transfer.py): interface and transfer logic.
- Customer_Source/ and Customer_Destination/ are the local example source and destination folders.

### FileIO

File and directory exercises using text streams, filesystem paths, and modification metadata.

- [iop1.py](FileIO/iop1.py): text-file reading and writing with exception handling.
- [osInferface.py](FileIO/osInferface.py): filesystem and path practice.
- [scriptAssi.py](FileIO/scriptAssi.py): scans matching text files and reports modification information.
- [IOAssi](FileIO/IOAssi/) contains supporting text, JSON, and image samples.

### FunctionPassMeanOrNice

Practice passing arguments and return values between functions.

- [mon1.py](FunctionPassMeanOrNice/mon1.py): a small function-to-function data-passing example.
- [mon2.py](FunctionPassMeanOrNice/mon2.py): an interactive nice-or-mean game with scoring, replay, and Windows sound effects.

### Gui

Tkinter exercises and a phonebook application.

- [Tkinter/pk_tki_1.py](Gui/Tkinter/pk_tki_1.py): name inputs with Submit and Cancel actions.
- [Tkinter/StudentTrackAssi.py](Gui/Tkinter/StudentTrackAssi.py): student information entry, a student table, and deletion of selected students.
- [Phonebook](Gui/Phonebook/): startup, interface, and supporting database functions split across phonebook_main.py, phonebook_gui.py, and phonebook_func.py.

### HtmlGeneratorTk

A Tkinter application that writes a default or custom HTML page and opens it in a browser.

- [web_page_generator.py](HtmlGeneratorTk/web_page_generator.py): the application.
- [index.html](HtmlGeneratorTk/index.html): generated output, overwritten when the application generates a page.

### MyRef

HTML help documents for Python fundamentals, object-oriented programming, Tkinter, SQLite, Django, and virtual environments.

- [Help table of contents](MyRef/index.html): document titles and nested section links.
- [Main knowledge base](index.html): searchable key terms and commands with related GitHub example files.
- Each help page includes a Terms and Commands Used section. Django.xmind is a supporting mind map.

### SqlConn

SQLite connection, table-creation, insert, and query exercises.

- [dbCrud.py](SqlConn/dbCrud.py) and [dbCrud2.py](SqlConn/dbCrud2.py): connections and SQL operations.
- [dbAssi.py](SqlConn/dbAssi.py): filename filtering and storage using a generator-based context manager.
- The .db files are practice databases; [sqlite3Cursor.html](MyRef/sqlite3Cursor.html) documents cursor operations.

### sqliteTk

An SQLite assignment workspace centered on [sqliteAssi.py](sqliteTk/sqliteAssi.py).

- Practices context-manager cleanup, table creation, parameterized inserts, and result iteration.
- test_database.db is the accompanying practice database. The script remains coursework in progress.
