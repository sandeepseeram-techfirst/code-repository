## Clearing GPU Memory
At times you will need to clear the GPUs memory, either to reset the GPU state when an experiment goes wrong, or, in between notebooks when you need a fresh start for a new set of exercises.

There are 3 primary ways to clear the GPU memory.

**[Soft Reset]** Use the ⟳ button on the menu directly above the notebook to reset the kernel of the current tab.

**[Hard Stop]** The square-in-circle icon below the file browser in the left-hand kernel menu houses the open kernels. Closing them will put a hard stop to their compute resources.

**[Soft Reset]** Via a code cell that we will be providing for you at the end of each notebook.

Below is one of these cells which you can run just to get into the right habit.

'''
import IPython
app = IPython.Application.instance()
app.kernel.do_shutdown(True)
'''
 