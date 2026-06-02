from flask import Blueprint , request , jsonify
from flask_jwt_extended import create_access_token , get_jwt
from extensions import db
from models import User

auth_bp = Blueprint('auth' , __name__)
# It is a mini app named auth

@auth_bp.route('/register' , methods=["POST"])
def register():

    # Step1- Jo data aa chuka ho usko lelo
    data = request.get_json()

    # step 2 :is email exists
    existing_user = User.query.filter_by(email=data["email"]).first()

    if existing_user:
        return jsonify({
            "message": "Email Already Exist"
        }) , 400
    
    new_user = User(
        name=data["name"],
        email=data["email"],
        password=data["password"],
        role='trekker'
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "Registered Successfully!"})

@auth_bp.route("/login" , methods=["POST"])
def login():
    
    data = request.get_json()

    user = User.query.filter_by(email=data["email"]).first()

    if not user:
        return jsonify({"message":"Email Not Found"}) , 404
    # status code 404 esiliye diya kyuki 404 ka matlab hota hai not found aur esme bhi email is not found ho rha hai
    
    if user.password != data["password"]:
        return jsonify({"message":"Wrong Password"}) , 401
    # status 401 esiliye kyuki agar tmhra email sahi hai per tumhara password galat hai to tum unauthorized tarike se acces kar rhe ho aur 401 bhi unauthorized ke liye use hota hai
    
    if not user.is_active:
        return jsonify({"message":"Account Deactivated"}) , 403
    # aab jab deactvate hai account to 403 ka use karenge kyuki ye forbidden ke liye use hota hai

    # now Create Tokens

    token = create_access_token(
        identity=str(user.id),
        additional_claims={
            "id":user.id,
            "role":user.role,
        }
    )

    # Ab token and role aur name wapas frontend me bhej do taki wo har link ke click pe verify kar sakye user ko

    return jsonify({
        "token":token,
        "role":user.role,
        "name":user.name,
    }) , 200