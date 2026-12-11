# Fake News Detection Using Machine Learning

A small web app that reads a news article and tells you whether it looks real or fake. I built it to explore how machine learning can help with the spread of misleading information online.

## Why I built this

News and social media spread fast, and so does false information. Nobody has the time to fact-check every article they come across, so I wanted to see how far a simple, well-understood model could go in flagging suspicious news automatically.

## How it works

You paste in the text of a news article. The app cleans it up, turns the words into numbers using TF-IDF, and passes them to a logistic regression model I trained. The result, real or fake, shows up on the page right away.

## Built with

- **Language:** Python
- **Model:** Logistic Regression
- **Text processing:** TF-IDF (unigrams and bigrams)
- **Libraries:** Pandas, NumPy, Scikit-learn
- **Backend:** Flask
- **Frontend:** HTML, CSS, JavaScript
- **Tools:** Google Colab for training, VS Code for the app

## The process

1. **Data:** I used the Fake and Real News dataset.
2. **Cleaning:** I tidied up the article text so the model sees consistent input.
3. **Features:** I converted the text to TF-IDF vectors, using both single words and two-word phrases.
4. **Training:** I trained a logistic regression classifier on those features.
5. **Evaluation:** I checked it with accuracy, precision, recall, F1-score and log loss.
6. **Deployment:** I wrapped the trained model in a Flask app so anyone can try it in a browser.

## Results

| Metric    |  Score |
| --------- | -----: |
| Accuracy  | 98.93% |
| Precision | 98.59% |
| Recall    | 99.15% |
| F1-Score  | 98.87% |
| Log Loss  | 0.0785 |

These scores come from the dataset I trained and tested on. Real-world news is messier, so I wouldn't expect the model to be this accurate on articles from other sources.

## Project structure

```text
Fake_news_detection/
├── app.py
├── train_model.py
├── model.pkl
├── tfidf.pkl
├── Fake.csv
├── True.csv
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
├── requirements.txt
└── README.md
```

## Running it yourself

1. Clone the repository:

   ```bash
   git clone https://github.com/jevitacordeiro5/Fake_news_detection.git
   ```

2. Go into the project folder:

   ```bash
   cd Fake_news_detection
   ```

3. Install the dependencies:

   ```bash
   pip install flask pandas numpy scikit-learn
   ```

4. Start the app:

   ```bash
   python app.py
   ```

5. Open your browser and go to `http://127.0.0.1:5000/`

## What it can do

- Classify a news article as real or fake
- Clean and process raw article text
- Show the result in a simple, easy-to-use web page
- Give a prediction in a moment

## What I did

I handled the whole project myself:

- Collected and prepared the dataset
- Cleaned the text and extracted TF-IDF features
- Trained and tuned the logistic regression model
- Evaluated it using several metrics
- Connected the model to a Flask backend
- Designed and built the frontend

## Where I'd like to take it next

- Try deep learning and more advanced NLP models
- Support more languages
- Get better at spotting misleading or manipulated content
- Experiment with checking news in real time

## A note on using it

This is an academic project made for learning. The model predicts based on patterns it picked up from its training data, so its answers are not proof that an article is true or false. Please don't treat it as the final word.

## About me

I'm Jevita Cordeiro, an MCA student and aspiring data analyst.

GitHub: [jevitacordeiro5](https://github.com/jevitacordeiro5)
