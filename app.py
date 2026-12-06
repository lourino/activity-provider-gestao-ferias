from flask import Flask, jsonify, request, render_template

from factory.scenario_factory import ScenarioFactory

app = Flask(__name__)


# --------------------------------------------------
# CONFIG URL
# --------------------------------------------------

@app.route("/config")
def config():
    return render_template("config.html")


# --------------------------------------------------
# JSON PARAMS URL
# --------------------------------------------------

@app.route("/json-params")
def json_params():
    return jsonify([
        {
            "name": "numColaboradores",
            "type": "integer"
        },
        {
            "name": "numDepartamentos",
            "type": "integer"
        },
        {
            "name": "nivelDificuldade",
            "type": "text/plain"
        }
    ])


# --------------------------------------------------
# ANALYTICS LIST URL
# --------------------------------------------------

@app.route("/analytics-list")
def analytics_list():
    return jsonify({
        "qualAnalytics": [
            {
                "name": "NivelDesempenho",
                "type": "text/plain"
            }
        ],
        "quantAnalytics": [
            {
                "name": "PedidosAprovados",
                "type": "integer"
            },
            {
                "name": "ConflitosResolvidos",
                "type": "integer"
            }
        ]
    })


# --------------------------------------------------
# DEPLOY URL
# --------------------------------------------------

@app.route("/deploy", methods=["POST"])
def deploy():
    data = request.get_json(silent=True) or {}
    activity_id = data.get("activityID")
    level = data.get("difficulty", "medium")

    generator = ScenarioFactory.create_generator(level)
    scenario = generator.generate()

    return jsonify({
        "activityID": activity_id,
        "url": f"https://activity-provider-gestao-ferias.onrender.com/activity/{activity_id}",
        "scenario": scenario
    })


# --------------------------------------------------
# STUDENT ACTIVITY
# --------------------------------------------------

@app.route("/activity/<activity_id>", methods=["GET", "POST"])
def activity(activity_id):
    return jsonify({
        "activityID": activity_id,
        "message": "Simulador de Gestao de Ferias iniciado."
    })


# --------------------------------------------------
# ANALYTICS URL
# --------------------------------------------------

@app.route("/analytics", methods=["POST"])
def analytics():
    data = request.get_json(silent=True) or {}
    activity_id = data.get("activityID")

    return jsonify([
        {
            "inveniraStdID": "1001",
            "quantAnalytics": [
                {
                    "name": "PedidosAprovados",
                    "type": "integer",
                    "value": 15
                },
                {
                    "name": "ConflitosResolvidos",
                    "type": "integer",
                    "value": 6
                }
            ],
            "qualAnalytics": [
                {
                    "name": "NivelDesempenho",
                    "type": "text/plain",
                    "value": "Muito Bom"
                }
            ]
        }
    ])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
