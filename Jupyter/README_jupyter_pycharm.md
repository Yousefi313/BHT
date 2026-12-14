# Jupyter in PyCharm + export to HTML (cheat sheet)

## 1. Setup (once per project)
1. Open the project in PyCharm and make sure a Python interpreter is set:
   Settings → Project → Python Interpreter.
2. Install Jupyter into that interpreter (PyCharm Terminal tab):
   ```
   pip install jupyter nbconvert
   ```

## 2. Work with a notebook
- New notebook: right-click a folder → New → Jupyter Notebook.
- Open an existing one: double-click the `.ipynb` file.
- Run a cell: `Shift+Enter` (runs it and moves to the next cell).
- Run all cells: the "Run All" button (▶▶) in the notebook toolbar.
- Add a cell: hover between cells and click "+ Code" or "+ Markdown".
- Restart the kernel if variables get mixed up: the restart button in the toolbar.
- Save: `Ctrl+S` (`Cmd+S` on Mac). Outputs are saved in the `.ipynb`.

## 3. Export to HTML (for submission)
In the PyCharm Terminal:
```
cd path/to/BHT/Trees            # go to the notebook's folder
ls *.ipynb                       # see the exact file name
jupyter nbconvert --to html --execute my_exercise.ipynb
```
- `--execute` runs all cells first, so the HTML has the code AND the outputs.
- Without `--execute`, it exports only the outputs already saved in the file
  (so do Run All + save first).
- The HTML appears next to the notebook: `my_exercise.html`.
- Name with spaces? Use quotes: `"my exercise.ipynb"`.

## 4. Common errors
| Error | Fix |
|---|---|
| `pattern 'x.ipynb' matched no files` | Wrong name or wrong folder: `cd` into the folder, check with `ls`. |
| `jupyter: command not found` | Run `pip install jupyter nbconvert` in the PyCharm terminal. |
| Export stops with an error in a cell | A cell raises an exception with `--execute`: fix the code, or export without `--execute`. |

## 5. Submission checklist
- [ ] Run all cells top to bottom without errors
- [ ] Save the `.ipynb`
- [ ] `jupyter nbconvert --to html --execute file.ipynb`
- [ ] Open the `.html` in a browser and check the outputs are visible
- [ ] Upload both the `.ipynb` and `.html`
