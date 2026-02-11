# 🎃 Pumpkin Seed Variety Classification

## Project Overview
A machine learning project that classifies pumpkin seeds into two varieties:
- **Çerçevelik** (Class 0)
- **Ürgüp Sivrisi** (Class 1)

The system uses morphological measurements of pumpkin seeds to make predictions with **93.6% accuracy** using Random Forest Classifier.

## 🚀 Features
- Data preprocessing with outlier removal and feature scaling
- Comprehensive Exploratory Data Analysis (EDA)
- Multiple ML algorithms comparison:
  - Logistic Regression
  - Decision Tree
  - Random Forest (Best: 93.6% accuracy)
  - Multinomial Naive Bayes
  - Support Vector Machine
  - Gradient Boosting
- Flask web application for easy predictions
- Beautiful, responsive UI

## 📊 Dataset
- **Samples**: 2,500 pumpkin seeds
- **Features**: 8 morphological measurements
  - Area (scaled)
  - Perimeter (scaled)
  - Major Axis Length (scaled)
  - Solidity
  - Extent
  - Roundness
  - Aspect Ratio
  - Compactness
- **Classes**: 2 (Çerçevelik, Ürgüp Sivrisi)

## 🛠️ Technologies Used
- **Python 3.12**
- **Pandas** - Data manipulation
- **NumPy** - Numerical operations
- **Scikit-learn** - Machine learning
- **Matplotlib & Seaborn** - Data visualization
- **Flask** - Web framework
- **Pickle** - Model serialization

## 📁 Project Structure
```
pumpkin_project/
├── app.py                          # Flask web application
├── model_training.py               # ML model training script
├── model.pkl                       # Saved trained model
├── Pumpkin_Seeds_Dataset.xlsx     # Dataset
├── templates/
│   ├── index.html                 # Home page
│   └── predict.html               # Prediction form page
└── README.md                       # Project documentation
```

## 🔧 Installation

### Prerequisites
- Python 3.x
- pip

### Install Dependencies
```bash
pip install pandas numpy scikit-learn matplotlib seaborn flask openpyxl
```

## 🎯 Usage

### Training the Model
```bash
python model_training.py
```
This will:
1. Load and preprocess the dataset
2. Train 6 different ML models
3. Compare their performance
4. Save the best model as `model.pkl`

### Running the Web Application
```bash
python app.py
```
Then open your browser and navigate to:
```
http://127.0.0.1:5000
```

### Using the Web Interface
1. Click "Get Started - Classify Now"
2. Enter the 8 seed measurements
3. Click "Predict Seed Variety"
4. View the classification result

## 📈 Model Performance

| Model | Accuracy |
|-------|----------|
| **Random Forest** | **93.6%** ⭐ |
| Gradient Boosting | 93.0% |
| Decision Tree | 91.2% |
| Support Vector Machine | 81.0% |
| Logistic Regression | 79.0% |
| Multinomial Naive Bayes | 65.8% |

## 🎨 Web Interface Screenshots

### Home Page
- Welcome screen with project information
- Feature highlights
- Class descriptions
- "Get Started" button

### Prediction Page
- Input form for 8 seed measurements
- Real-time prediction
- Result display with classification

## 🧪 Example Prediction

**Input:**
- Area: 0.5123
- Perimeter: 0.4567
- Major Axis Length: 0.3456
- Solidity: 0.9902
- Extent: 0.7453
- Roundness: 0.8963
- Aspect Ratio: 1.4809
- Compactness: 0.8207

**Output:** "Your seed lies in Çerçevelik class"

## 📝 Data Preprocessing Steps
1. **Outlier Removal**: IQR method on Area column
2. **Feature Scaling**: MinMaxScaler on Area, Perimeter, Major_Axis_Length
3. **Feature Selection**: Dropped 4 less important features
4. **Train-Test Split**: 80-20 split

## 🔍 Exploratory Data Analysis
- Descriptive statistics
- Class distribution visualization
- Correlation heatmap
- Univariate analysis
- Bivariate analysis
- Multivariate analysis

## 🤝 Contributing
This is an educational project. Feel free to fork and enhance!

## 📄 License
Educational project for learning purposes.

## 👨‍💻 Author
Created as part of SmartInternz Guided Project

## 🙏 Acknowledgments
- Dataset: Pumpkin seed morphological measurements
- SmartInternz for project guidance
- Machine Learning community for resources

---
**Happy Classifying! 🎃✨**
