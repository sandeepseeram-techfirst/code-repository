# JupyterLab (NVIDIA DLI, "Rapid Application Development using Large Language Models")

## 1. JupyterLab interface

JupyterLab is the lab's working environment. It gives you:
- **Menu bar** (File, Edit, View, Run, Kernel, Tabs, Settings, Help) at the top.
- **File browser** in the left sidebar. A double-click opens a file in a new tab.
- **Main work area** with tabbed views. You can move, split and close tabs. It opens on the Launcher page.
- **Terminal access.** The Launcher can open a shell into the underlying Ubuntu OS.
- **Left-sidebar tools** in this deployment: Running Terminals and Kernels, GPU Dashboards, Table of Contents and Extension Manager.

### Cells
Notebooks are a sequence of **Markdown cells** (prose) and **code cells** (executable Python).

## 2. Code cell 1: smoke test

```python
print('This is just a simple print statement')
```

This confirms the kernel is connected and executing. Its output appears directly under the cell. 
It's a sanity check that your environment works.

## 3. Clearing GPU memory

### Why it matters
A Python kernel holds on to GPU memory for as long as it lives. That includes loaded models, tensors and CUDA contexts. LLM notebooks load large models, so a leftover model from one notebook can cause out-of-memory errors in the next one. Memory is also not reliably freed by `del model` alone, because of lingering references and PyTorch's caching allocator. The reliable fix is to end the process that owns the GPU memory.

### Three methods
| Method | Type | How |
|---|---|---|
| 1. Restart kernel | Soft reset | Click the ⟳ button in the notebook toolbar. It restarts only the current notebook's kernel. |
| 2. Shut down kernels | Hard stop | Use the "Running Terminals and Kernels" panel in the left sidebar. Closing a kernel stops its compute resources. |
| 3. Code cell | Soft reset | Run the shutdown cell that appears at the end of each notebook. |

The notebook labels method 3 a soft reset. In practice it is closer to method 1, because it shuts down the current kernel from inside the notebook. Method 2 is the forceful option.

### Code cell 2: programmatic shutdown

```python
import IPython
app = IPython.Application.instance()
app.kernel.do_shutdown(True)  
```

- `IPython.Application.instance()` returns the running IPython application singleton. Inside a Jupyter kernel, that object holds the kernel.
- `app.kernel` is the active `ipykernel` instance.
- `do_shutdown(True)` shuts the kernel down. The `True` argument is the `restart` flag, so the kernel restarts automatically instead of staying dead.
- When the process dies, the OS and CUDA driver reclaim all of its GPU allocations. The restarted kernel starts clean, with no variables, imports or loaded models. 
 

 