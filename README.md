# RUGVED Python, computer vision, and ML exercises

Python practice tasks, exploratory data analysis, an OpenCV tracking exercise, and a regression experiment.

| Folder | Contents |
| --- | --- |
| [task1-pythonbasics](task1-pythonbasics) | Standalone Python exercises. |
| [task2-pythonlibraries](task2-pythonlibraries) | A Jupyter notebook for analysis and visualization with pandas and Matplotlib. |
| [task3-OpenCV](task3-OpenCV) | Green-ball tracking using HSV thresholding, contours, and a trajectory trail. |
| [task4-EDAandML](task4-EDAandML) | Vehicle CO₂ emissions regression. On the filtered dataset, the 80/20 split produced a validation MAE of 2.69 g/km. |
| [task5-learningtechniques](task5-learningtechniques) | Compare K-means clusters in penguin measurements and use a decision tree on categorical sample data. |

Run a standalone exercise with `python3 task1-pythonbasics/quest1.py`. For the notebooks and OpenCV exercise, install `jupyter numpy pandas matplotlib seaborn scikit-learn opencv-python` in a virtual environment.

The analysis notebooks expect input CSVs, and the tracking script expects `Ball_Tracking.mp4` in its working directory. These inputs are not included.

## Run the later exercises

- Supply `task4.csv` for the [CO₂ notebook](task4-EDAandML/task41.ipynb). The regression pipeline fits scaling and one-hot encoding on training rows. The inputs include measured fuel consumption, so it estimates emissions when those figures are available.
- Place `penguins.csv` and `drug200.csv` beside their notebooks under `task5-learningtechniques/`. Use each notebook’s own folder as its working directory. The decision tree is a classroom exercise with no clinical application.
- Run `python3 task3-OpenCV/balltrack.py /path/to/clip.mp4` with a local video. The tracker stops connecting points when it loses sight of the ball. Press **d** or **Escape** to exit.
