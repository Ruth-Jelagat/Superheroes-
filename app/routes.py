from flask import request, jsonify
from flask_restful import Api, Resource
from config import db
from app.models import Hero, Power, HeroPower

api = Api()


class Heroes(Resource):
    def get(self):
        heroes = Hero.query.all()
        return [hero.to_dict() for hero in heroes], 200


class HeroByID(Resource):
    def get(self, id):
        hero = Hero.query.get(id)
        if not hero:
            return {"error": "Hero not found"}, 404

        return {
            "id": hero.id,
            "name": hero.name,
            "super_name": hero.super_name,
            "hero_powers": [
                {
                    "id": hp.id,
                    "hero_id": hp.hero_id,
                    "power_id": hp.power_id,
                    "strength": hp.strength,
                    "power": hp.power.to_dict()
                } for hp in hero.hero_powers
            ]
        }, 200


class Powers(Resource):
    def get(self):
        powers = Power.query.all()
        return [power.to_dict() for power in powers], 200


class PowerByID(Resource):
    def get(self, id):
        power = Power.query.get(id)
        if not power:
            return {"error": "Power not found"}, 404
        return power.to_dict(), 200

    def patch(self, id):
        power = Power.query.get(id)
        if not power:
            return {"error": "Power not found"}, 404

        try:
            data = request.get_json()
            power.description = data["description"]
            db.session.commit()
            return power.to_dict(), 200
        except Exception as e:
            return {"errors": [str(e)]}, 400


class HeroPowers(Resource):
    def post(self):
        try:
            data = request.get_json()
            hero_power = HeroPower(
                strength=data["strength"],
                hero_id=data["hero_id"],
                power_id=data["power_id"]
            )
            db.session.add(hero_power)
            db.session.commit()

            return {
                "id": hero_power.id,
                "hero_id": hero_power.hero_id,
                "power_id": hero_power.power_id,
                "strength": hero_power.strength,
                "hero": hero_power.hero.to_dict(),
                "power": hero_power.power.to_dict()
            }, 201

        except Exception as e:
            return {"errors": [str(e)]}, 400


api.add_resource(Heroes, "/heroes")
api.add_resource(HeroByID, "/heroes/<int:id>")
api.add_resource(Powers, "/powers")
api.add_resource(PowerByID, "/powers/<int:id>")
api.add_resource(HeroPowers, "/hero_powers")