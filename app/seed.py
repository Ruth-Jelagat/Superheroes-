from app import create_app
from config import db
from app.models import Hero, Power, HeroPower

app = create_app()

with app.app_context():
    Hero.query.delete()
    Power.query.delete()
    HeroPower.query.delete()

    hero = Hero(name="Kamala Khan", super_name="Ms. Marvel")
    power = Power(
        name="flight",
        description="gives the wielder the ability to fly through the skies at supersonic speed"
    )

    db.session.add_all([hero, power])
    db.session.commit()
