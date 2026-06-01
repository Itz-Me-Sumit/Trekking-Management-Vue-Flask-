from app import create_app
from extensions import db
from models import User

app = create_app()

with app.app_context():

    # Step 1-> creating all tables 
    db.create_all()
    print("Table Created !")

    #step2 - create admin
    admin = User.query.filter_by(role="admin").first()

    if not admin:
        admin = User(
            name     = "Admin",
            email    = "admin@gmail.com",
            password = "admin123",
            role     = "admin"
        )
        db.session.add(admin)
        db.session.commit()
        print("Admin created!")
        print("Email: admin@gmail.com")
        print("Password : admin123")
    else:
        print("Admin already exists!")