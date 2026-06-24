from flask import Blueprint, request, jsonify
from extensions import db
from models import User, StaffProfile
from routes.decorators import role_required

staff_bp = Blueprint('staff', __name__)

@staff_bp.route('/admin/staff', methods=['POST'])
@role_required('admin')
def create_staff():
    data = request.get_json()

    # email already kisi User ke pass hai kya, check karna padega
    # (kyunki User.email unique=True hai models.py me)
    existing_user = User.query.filter_by(email=data['email']).first()
    if existing_user:
        return jsonify({'message': 'Email Already Exist'}), 400

    # Step 1 - User row banao role='staff' ke saath
    new_user = User(
        name=data['name'],
        email=data['email'],
        password=data['password'],
        role='staff'
    )
    db.session.add(new_user)
    db.session.commit()
    # commit zaroori hai yaha, kyunki StaffProfile ko new_user.id chahiye
    # (jo tabhi milega jab DB me row commit/insert ho jaaye)

    # Step 2 - StaffProfile row banao, sirf user_id aur phone bhar do
    # baaki sab (aadhar, bank, profile_pic) staff khud profile complete karte waqt bharega
    new_staff_profile = StaffProfile(
        user_id=new_user.id,
        phone=data.get('phone')
    )
    db.session.add(new_staff_profile)
    db.session.commit()

    return jsonify({'message': 'Trek Staff Created Successfully!'}), 201