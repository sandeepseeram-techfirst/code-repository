````markdown
# Notebook 0: JupyterLab  

Part of NVIDIA's *Rapid Application Development using Large Language Models* lab. This notebook introduces the JupyterLab environment.

## 1. The Interface

- **Menu bar** at the top.
- **File browser** in the left sidebar.
- **Main work area** with tabbed views, starting on the Launcher page.
- Double-click a file to open it in a new tab.
- Notebooks consist of **content (Markdown) cells** and **code cells**.
- Run a cell: select it, then press `Shift+Enter` or click **Run**.
- If a content cell switches to edit mode, press `Shift+Enter` to return it to read mode.

## 2. Try It

```python
print('This is just a simple print statement')
```

Expected output:

```
This is just a simple print statement
```

## 3. Clearing GPU Memory

Clear GPU memory when an experiment goes wrong, or between notebooks for a fresh start.

| Method | Type | How |
|---|---|---|
| Kernel restart | Soft reset | Click the ⟳ button above the notebook |
| Shut down kernels | Hard stop | Use the kernels panel (square-in-circle icon) in the left sidebar |
| Shutdown code cell | Soft reset | Run the cell at the end of each notebook |

Shutdown cell:

```python
import IPython
app = IPython.Application.instance()
app.kernel.do_shutdown(True)
```

Output: `{'status': 'ok', 'restart': True}`, which means the kernel restarted and freed GPU memory.

## Takeaway

Run cells with `Shift+Enter`. Run the shutdown cell at the end of every notebook so the next one starts with free GPU memory.
````

 