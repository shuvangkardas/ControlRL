
### Detailed Presentation and Tutorial

<iframe width="560" height="315" src="https://www.youtube.com/embed/VHaU37TVyg8?si=QQHsNqiuoX1GC67O" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>


### Continuous Development and Continuous Testing

```
pip install -e .
```
- This tells pip to install your package in "editable" mode so that changes in your source code are immediately reflected in the installed package. Now, in your tests you can simply do:

- When you install your module in editable mode (using pip install -e .), it creates a symbolic link to your source code rather than copying the files. This means that any changes you make in your src/my_package directory are immediately reflected when you run your tests or use the module in your project.

How to import module
```
from my_package import module1
```

## Example Project

Run `Main_DuoIBR_V1.ipynb` example project
