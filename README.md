# Google Ads Headline Generator

A small Python app that writes Google Ads headlines for non-profits. You type in a programme or event and it returns 5 short headlines.

Google Ads allows up to 30 characters per headline. AI models often miscount characters, so the app checks the length of each headline in Python and marks any that are too long.

## Example

Input: `CV workshop for students`

```
1. CV Workshop for Students (24 characters, OK)
2. Build a Stronger CV (19 characters, OK)
3. Make Your CV Stand Out (22 characters, OK)
4. Get Help With Your CV (21 characters, OK)
5. CV Tips for What's Next (23 characters, OK)
```

## How it works

1. A LangChain prompt template adds your input to a set of rules.
2. The prompt is sent to an OpenAI model.
3. Python counts the characters in each headline.
4. Gradio shows the result on a simple web page.

## Run it yourself

You need Python 3.10 or later and an OpenAI API key.

```
pip install -r requirements.txt
```

Create a file called `.env` in the same folder and add your key:

```
OPENAI_API_KEY=your_key_here
```

Then start the app:

```
python app.py
```

Open the link shown in the terminal. Using the OpenAI API costs a small amount per request.

## Limitations

Check the headlines before using them in a real ad. The app checks length only, not whether a headline is accurate or follows Google Ads policy.

## Background

I built the first version during DataCamp's LLM Application Fundamentals course, with help from an AI assistant. The idea came from my volunteer work on Google Ads for a non-profit. The length check was added afterwards.
