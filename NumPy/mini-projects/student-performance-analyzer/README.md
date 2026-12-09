# 📊 Student Performance Analysis using NumPy

## 📌 Project Overview

This project performs student performance analysis using Python and NumPy. It analyzes students' marks across multiple subjects and calculates important statistical measurements to evaluate academic performance.

The project demonstrates how NumPy can efficiently handle numerical data, array operations, statistical calculations, sorting, and data normalization.

## 🎯 Features

- Calculate average marks of each student.
- Calculate average marks of each subject.
- Identify the highest and lowest scoring students.
- Find the highest and lowest marks in each subject.
- Identify students scoring above the subject averages in all subjects.
- Calculate student percentages.
- Normalize marks using Min-Max Normalization.
- Calculate weighted scores using matrix multiplication.
- Calculate overall class average.
- Find the highest marks index in each subject.
- Count students scoring above 80 in each subject.
- Sort students according to their average marks.
- Identify students with weighted scores above 80.
- Find second-highest marks in each subject.
- Calculate standard deviation for each subject.
- Identify the top two students based on weighted scores.

## 🛠️ Technologies Used

- **Python**
- **NumPy**

## 📂 Project Structure

```text
NumPy/
└── Student-Performance-Analysis/
    ├── student_analysis.py
    └── README.md
```

## 📊 Dataset

The project uses a sample dataset containing five students and three subjects.

| Student | Mathematics | Physics | Chemistry |
|---------|------------:|--------:|----------:|
| Aman    | 70 | 80 | 90 |
| Rahul   | 60 | 75 | 85 |
| Priya   | 90 | 95 | 80 |
| Rohit   | 50 | 65 | 70 |
| Sneha   | 85 | 90 | 95 |

## 🧮 NumPy Concepts Practiced

| NumPy Function | Purpose |
|----------------|---------|
| `np.array()` | Create arrays |
| `np.mean()` | Calculate averages |
| `np.argmax()` | Find maximum value index |
| `np.argmin()` | Find minimum value index |
| `np.max()` | Find maximum values |
| `np.min()` | Find minimum values |
| `np.sum()` | Calculate sums |
| `np.all()` | Check multiple conditions |
| `np.where()` | Apply conditional operations |
| `np.partition()` | Find elements at specific sorted positions |
| `np.argsort()` | Sort array indices |
| `np.std()` | Calculate standard deviation |
| `np.dot()` | Perform matrix multiplication |
| `np.sort()` | Sort array elements |

## ⚙️ Installation and Execution

**1. Clone the repository**

```bash
git clone https://github.com/Raeev19/AI-ML-Learning-Journey.git
```

**2. Navigate to the project directory**

```bash
cd AI-ML-Learning-Journey/NumPy/Student-Performance-Analysis
```

**3. Install NumPy**

```bash
pip install numpy
```

**4. Run the project**

```bash
python student_analysis.py
```

## 📚 Learning Outcomes

Through this project, I practiced:

- Working with multidimensional NumPy arrays.
- Understanding array indexing and slicing.
- Using axis-based operations.
- Applying Boolean masking and conditional selection.
- Performing statistical analysis.
- Implementing sorting and ranking operations.
- Understanding normalization and weighted calculations.

## 🚀 Future Improvements

- Add more students and subjects.
- Read student data from CSV files.
- Generate graphical performance reports using Matplotlib.
- Build a student performance dashboard.

## 🖥️ Sample Output

```text
Average marks of each student: [80.         73.33333333 88.33333333 61.66666667 90.        ]

Average marks of each subject: [71. 81. 84.]

Topper: Sneha
Highest average: 90.0

Lowest scorer: Rohit
Lowest average: 61.666666666666664

Highest marks in each subject: [90 95 95]

Second highest marks in each subject: [85 90 90]

Lowest marks in each subject: [50 65 70]

Students who scored above average in all subjects: ['Sneha']

Percentage of each student: [80.         73.33333333 88.33333333 61.66666667 90.        ]

Normalized marks of each student:
 [[0.5        0.66666667 0.83333333]
  [0.33333333 0.58333333 0.75      ]
  [0.83333333 1.         0.83333333]
  [0.         0.25       0.41666667]
  [0.75       0.83333333 1.        ]]

Weighted scores of each student: [79.  72.  88.5 60.5 89.5]

Overall class average: 77.33333333333333

Index of highest marks in each subject: [2 2 4]

Number of students who scored above 80 in each subject: [2 2 3]

Students sorted based on their average marks:
['Sneha' 'Priya' 'Aman' 'Rahul' 'Rohit']

Students whose weighted score is above 80: ['Priya' 'Sneha']

Standard deviation of marks in each subject:
[14.14213562 10.77032961  8.60232527]

Top 2 students based on weighted scores:
['Sneha' 'Priya']
```

**Note:** The output above corresponds to your current code. It does not include the two unfinished challenges.

## 👨‍💻 Author

**Dev Raj**

B.Tech CSE (Artificial Intelligence)

GitHub: [@Raeev19](https://github.com/Raeev19)

---

⭐ If you find this project useful, feel free to explore the repository!