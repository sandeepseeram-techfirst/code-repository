## AI Forecasting & Predictions 

AI Predictions refers to the use of artificial intelligence algorithms and models to forecast future outcomes based on historical data and patterns. These predictions can vary across multiple domains, including economic trends, consumer behavior, disease outbreaks, weather forecasting, and more.

By leveraging machine learning techniques, AI Predictions can analyze large datasets to identify correlations and generate accurate predictions, making them an invaluable tool for decision-makers in various industries.

### Use cases
Forecasting outcomes and decisions.

* Its example questions include a probability ("would an agent steal frontier model weights before 2030?"), a number ("Anthropic's ARR at year end"), a date ("when do Ford's US EV sales pass 250,000 a year?"), a pick from options ("next president of France"), and the effect of a policy ("how much does weekday traffic fall if Chicago charges $9 or $15 to drive downtown?").

* Forecasting inside your AI tools. You can connect it to Claude (claude.ai, Claude Desktop or Claude Code) as an MCP server. The site says Claude can then forecast the outcomes of your decisions and pass along what it knows about you, so the forecast fits your situation. Cursor and Codex integrations are also listed.

### Market
Two different kinds of "AI forecasting" are in play here. 
**FutureSearch** belongs to the first kind, which uses LLM agents to forecast events. 
The second kind is **classic ML demand and time-series forecasting**, which big enterprises run.

### How event-forecasting services work
They use LLM agents that reason over evidence and output a scored prediction. One 2026 survey sorts them into three types.

1. Standalone LLM workflows that work from encoded time series or event context.

2. Tool- and retrieval-augmented agents that pull in external evidence. Most event forecasters, likely including FutureSearch, are here.

3. Hybrid systems that pair LLMs with statistical or foundation models.

A common technique is to run the model several times and average the predictions. One study averaged five predictions per question to reduce outlier noise.

### How they're evaluated

1. **Brier score.** This is the mean squared error between forecast probabilities and outcomes, so lower is better. In one study on 464 Metaculus questions, o3 scored 0.1352. That beat the human crowd at 0.149 but lagged the 0.121 score from a superforecaster-style comparison. Frontier models did better than the crowd but still trailed expert forecasters.

2. **ForecastBench.** The Forecasting Research Institute runs it as an automated benchmark. It ingests new questions nightly and starts a new round every two weeks, sampling 500 questions for LLMs and 200 for humans. It uses a difficulty-adjusted Brier score so forecasters who answer different questions can be compared fairly. Its questions mix prediction markets with official statistics.

3. **Metaculus FutureEval and Prophet Arena.** FutureEval runs a live bot tournament and a model leaderboard. Prophet Arena scores calibration and accuracy against the market.

Avoiding contamination. A model trained on post-event data could simply remember the answer, so these benchmarks use live questions that resolve later. The survey still names measurement as a central limitation. It calls for better calibration under distribution shift, live evaluation that resists contamination, and reporting cost alongside accuracy.

### AI Predictions Core Features

1. Data Analysis: AI Predictions tools can analyze vast amounts of historical data to identify trends and patterns that may influence future events.
2. Forecasting: These tools utilize advanced algorithms to create forecasts, helping users make informed decisions based on predicted outcomes.
3. Machine Learning: AI Predictions employ machine learning techniques to continuously improve the accuracy of predictions as more data becomes available.
4. Scenario Simulation: Users can run different scenarios to understand how various factors might impact outcomes, enhancing strategic planning. 