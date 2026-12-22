ApalePy is a package for processing data into tables and figures for APA 7th Edition publishing. We intend for our package to be used by students and researchers for preparing their statistics for publications, presentations, and posters.

APA journals have very specific standards which are difficult to configure in existing popular Python figure packages like Matplotlib. It's equally time-consuming and frustrating to build these tables by hand in a word processor. Users can obtain descriptive and inferential statistics, and produce APA standardized tables and figures.

ApalePy has three main classes for styling tables, figures, and calculating commonly used statistics in the field of psychology. There is also a helper class with functions for style formats shared by figures and tables.

Currently ApalePy supports standard line plot, scatter plot, and bar plot figure types. It can create descriptive statistics and participant characteristic tables. 

We recommend running this package in an isolated or virtual environment because it is dependent on other packages (pandas, python-docx, and matplotlib) for functioning. 
This package can be installed via 

- Jupyter notebooks: `%pip install git+https://github.com/zcalhoun-ui/ApalePy.git`

- The terminal: `pip install git+https://github.com/zcalhoun-ui/ApalePy.git`

All dependencies will be installed automatically, but you will need to specify `import pandas as pd` and `import matplotlib.pyplot as plt` within your script or virtual environment. 

Example usage of this package can be found in the Jupyter notebook `Sample_use.ipynb`. 

Full documentation of each class or method can be found by running `[class name]?` or `[class name].[function name]?` respectively.

