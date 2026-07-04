from flask import Flask, jsonify, render_template_string, request
from recommendation import get_recommendations

app = Flask(__name__)

HTML_PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Movie Recommendation App</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 0; padding: 0; background: linear-gradient(135deg, #111827, #1f2937); color: #f9fafb; }
    .container { max-width: 900px; margin: 0 auto; padding: 32px 20px; }
    .card { background: rgba(31, 41, 55, 0.95); border-radius: 16px; padding: 24px; box-shadow: 0 10px 30px rgba(0,0,0,0.25); }
    h1 { margin-top: 0; }
    form { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 12px; }
    input, select, button { padding: 10px 14px; border-radius: 8px; border: 1px solid #4b5563; font-size: 16px; }
    button { background: #2563eb; color: white; cursor: pointer; }
    button:hover { background: #1d4ed8; }
    .sample-buttons { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 16px; }
    .sample-btn { background: #374151; border-color: #6b7280; }
    .sample-btn:hover { background: #4b5563; }
    .result { margin-top: 16px; padding: 14px; border-radius: 10px; background: #374151; }
    .result h3 { margin: 0 0 6px; }
    .muted { color: #9ca3af; font-size: 14px; }
    .status { min-height: 24px; margin-bottom: 8px; }
  </style>
</head>
<body>
  <div class="container">
    <div class="card">
      <h1>Movie Recommendation App</h1>
      <p>Enter a MovieLens user ID to see personalized movie suggestions.</p>
      <form id="recommend-form">
        <input id="userId" type="number" min="1" max="610" placeholder="User ID" required>
        <select id="countSelect">
          <option value="5">5 movies</option>
          <option value="10">10 movies</option>
          <option value="15">15 movies</option>
        </select>
        <button type="submit">Get Recommendations</button>
      </form>
      <div class="sample-buttons">
        <button class="sample-btn" data-user="1" type="button">Try user 1</button>
        <button class="sample-btn" data-user="42" type="button">Try user 42</button>
        <button class="sample-btn" data-user="100" type="button">Try user 100</button>
      </div>
      <div id="status" class="status muted">Enter a user ID to begin.</div>
      <div id="results"></div>
    </div>
  </div>

  <script>
    const form = document.getElementById('recommend-form');
    const userInput = document.getElementById('userId');
    const countSelect = document.getElementById('countSelect');
    const resultsDiv = document.getElementById('results');
    const statusDiv = document.getElementById('status');
    const sampleButtons = document.querySelectorAll('.sample-btn');

    async function loadRecommendations(userId, count) {
      statusDiv.textContent = 'Generating recommendations...';
      resultsDiv.innerHTML = '';

      const response = await fetch('/api/recommend', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_id: Number(userId), count: Number(count) })
      });

      const data = await response.json();
      if (!response.ok) {
        statusDiv.textContent = data.error || 'Something went wrong';
        return;
      }

      statusDiv.textContent = `Showing ${data.recommendations.length} recommendations for user ${userId}`;
      if (data.recommendations.length === 0) {
        resultsDiv.innerHTML = '<div class="result">No recommendations available.</div>';
        return;
      }

      resultsDiv.innerHTML = data.recommendations.map(movie => `
        <div class="result">
          <h3>${movie.title}</h3>
          <div class="muted">Genres: ${movie.genres}</div>
          <div>Predicted rating: ${movie.predicted_rating}</div>
        </div>
      `).join('');
    }

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const userId = userInput.value;
      const count = countSelect.value;
      if (!userId) {
        statusDiv.textContent = 'Please enter a user ID.';
        return;
      }
      await loadRecommendations(userId, count);
    });

    sampleButtons.forEach(button => {
      button.addEventListener('click', () => {
        userInput.value = button.getAttribute('data-user');
        loadRecommendations(userInput.value, countSelect.value);
      });
    });
  </script>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML_PAGE)


@app.route("/api/recommend", methods=["POST"])
def recommend_api():
    data = request.get_json(silent=True) or {}
    user_id = data.get("user_id")
    count = data.get("count", 5)

    if user_id is None:
        return jsonify({"error": "Please provide a user_id."}), 400

    try:
        recommendations = get_recommendations(int(user_id), num_recommendations=int(count))
    except (ValueError, TypeError) as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify({"recommendations": recommendations})


if __name__ == "__main__":
    import os

    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
