from flask import jsonify, request
from config import create_app, db
from models import Hero, Power, HeroPower

app = create_app()

# --------------------
# GET /heroes
# --------------------
@app.get("/heroes")
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([
        hero.to_dict(only=("id", "name", "super_name"))
        for hero in heroes
    ]), 200


# --------------------
# GET /heroes/<id>
# --------------------
@app.get("/heroes/<int:id>")
def get_hero_by_id(id):
    hero = Hero.query.get(id)

    if not hero:
        return jsonify({"error": "Hero not found"}), 404

    return jsonify(hero.to_dict()), 200


# --------------------
# GET /powers
# --------------------
@app.get("/powers")
def get_powers():
    powers = Power.query.all()
    return jsonify([power.to_dict() for power in powers]), 200


# --------------------
# GET /powers/<id>
# --------------------
@app.get("/powers/<int:id>")
def get_power_by_id(id):
    power = Power.query.get(id)

    if not power:
        return jsonify({"error": "Power not found"}), 404

    return jsonify(power.to_dict()), 200


# --------------------
# PATCH /powers/<id>
# --------------------
@app.patch("/powers/<int:id>")
def update_power(id):
    power = Power.query.get(id)

    if not power:
        return jsonify({"error": "Power not found"}), 404

    try:
        data = request.get_json()
        power.description = data.get("description")
        db.session.commit()
        return jsonify(power.to_dict()), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 422


# --------------------
# POST /hero_powers
# --------------------
@app.post("/hero_powers")
def create_hero_power():
    try:
        data = request.get_json()

        hero_power = HeroPower(
            strength=data["strength"],
            hero_id=data["hero_id"],
            power_id=data["power_id"]
        )

        db.session.add(hero_power)
        db.session.commit()

        return jsonify(hero_power.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 422


if __name__ == "__main__":
    app.run(debug=True)



