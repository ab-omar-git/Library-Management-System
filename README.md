# Library Management System

A Library Management System built in Python that allows librarians to manage books and members through both a **Command Line Interface (CLI)** and a **Graphical User Interface (GUI)** built with Tkinter.

> **Note**
>
> This repository contains **two versions** of the project on separate Git branches:
>
> - **main** Command Line Interface (CLI)
> - **gui_main_branch** Tkinter Graphical User Interface (GUI)
>
> Switch branches to access the version you want.
>
> Check **requirements.txt** for sample data if you want to test the code.

---

## Features

### Book Management

- Add books
- Remove books
- Update book information
- Search books
- Sort books
- List all books

### Member Management

- Add members
- Remove members
- Update member information
- Search members
- Sort members
- List all members

### Borrowing System

- Borrow books
- Return books

### Data Persistence

- Save library data
- Load saved data automatically

---

# Versions

## 1. Command Line Interface (CLI)

The default **main** branch contains the terminal-based version of the application.

Run:

```bash
python main.py
```

---

## 2. Graphical User Interface (GUI)

The **gui_main_branch** contains a GUI built using Tkinter.

Switch to the GUI branch:

```bash
git switch gui-main-branch
```

Run:

```bash
python graphical_user_interface.py
```

To return to the CLI version:

```bash
git switch main
```

---

# Installation

Clone the repository:

```bash
git clone git@github.com:ab-omar-git/Library-Management-System.git
```

Move into the project directory:

```bash
cd Library-Management-System
```

Run the CLI version:

```bash
python main.py
```

Or switch to the GUI version:

```bash
git switch gui-main-branch
python graphical_user_interface.py
```

---


# License

This project is licensed under the MIT License.

See the **LICENSE** file for more information.
