from flask import Blueprint, jsonify
from models import StaffProfile, Booking, Trek, TrekStaff
from routes.decorators import role_required

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/staff', methods=['GET'])
@role_required('admin')
def get_all_staff():


    staff_list = StaffProfile.query.all()
    result = []

    for staff in staff_list:
        # staff.assigned_treks ek list hai TrekStaff rows ki
        # len() se seedha count nikal rahe hai - distinct treks ki zarurat nahi, jitni baar gaya utna hi count
    
        trek_count = len(staff.assigned_treks)

        result.append({
            'staff_id': staff.id,
            'username': staff.user.name,
            'trek_count': trek_count
        })

    return jsonify(result), 200


@admin_bp.route('/staff/<int:staff_id>', methods=['GET'])
@role_required('admin')
def get_staff_profile(staff_id):
    
    staff = StaffProfile.query.get(staff_id)
    
    if not staff:
        return jsonify({'message': 'Staff Not Found'}), 404

    treks_history = []

    # staff.assigned_treks list ke har TrekStaff row ke liye uska trek nikal ke
    # uss trek ke booked trekkers count karenge
    
    
    for trek_staff in staff.assigned_treks:
        trek = trek_staff.trek
    
        trekker_count = Booking.query.filter_by(
            trek_id=trek.id,
            booking_status='Booked'
        ).count()

        treks_history.append({
            'trek_name': trek.name,
            'trekker_count': trekker_count
        })

    response = {
        'staff_id': staff.id,
        'username': staff.user.name,
        'joining_date': staff.joining_date,
        'experience': trek_count_for_response(staff),
        'profile_pic': staff.profile_pic,
        'treks_history': treks_history
    }

    return jsonify(response), 200


def trek_count_for_response(staff):
    return len(staff.assigned_treks)



@admin_bp.route('/treks', methods=['POST'])
@role_required('admin')
def create_trek():
    data = request.get_json()

    new_trek = Trek(
        name=data['name'],
        description=data['description'],
        location=data['location'],
        difficulty=data['difficulty'],
        duration_days=data['duration_days'],
        total_slots=data['total_slots'],
        available_slots=data['total_slots'],
        # available_slots ko total_slots jaisa hi rakha hai shuru me
        # kyunki naya trek bana hai to abhi koi booking hui hi nahi
        price=data['price']
    )
    db.session.add(new_trek)
    db.session.commit()

    return jsonify({'message': 'Trek Created Successfully!', 'trek_id': new_trek.id}), 201


@admin_bp.route('/treks', methods=['GET'])
@role_required('admin')
def get_all_treks():
    treks = Trek.query.all()
    result = []

    for trek in treks:
        result.append({
            'id': trek.id,
            'name': trek.name,
            'location': trek.location,
            'difficulty': trek.difficulty,
            'duration_days': trek.duration_days,
            'total_slots': trek.total_slots,
            'available_slots': trek.available_slots,
            'price': trek.price,
            'status': trek.status
        })

    return jsonify(result), 200


@admin_bp.route('/treks/<int:trek_id>', methods=['GET'])
@role_required('admin')
def get_trek(trek_id):
    trek = Trek.query.get(trek_id)
    if not trek:
        return jsonify({'message': 'Trek Not Found'}), 404

    return jsonify({
        'id': trek.id,
        'name': trek.name,
        'description': trek.description,
        'location': trek.location,
        'difficulty': trek.difficulty,
        'duration_days': trek.duration_days,
        'total_slots': trek.total_slots,
        'available_slots': trek.available_slots,
        'price': trek.price,
        'status': trek.status
    }), 200


@admin_bp.route('/treks/<int:trek_id>', methods=['PUT'])
@role_required('admin')
def update_trek(trek_id):
    trek = Trek.query.get(trek_id)
    if not trek:
        return jsonify({'message': 'Trek Not Found'}), 404

    data = request.get_json()

    # data.get('field', existing_value) - agar admin ne wo field bheji nahi
    # to purani value hi rakh lo, error nahi aayega
    trek.name = data.get('name', trek.name)
    trek.description = data.get('description', trek.description)
    trek.location = data.get('location', trek.location)
    trek.difficulty = data.get('difficulty', trek.difficulty)
    trek.duration_days = data.get('duration_days', trek.duration_days)
    trek.total_slots = data.get('total_slots', trek.total_slots)
    trek.price = data.get('price', trek.price)
    trek.status = data.get('status', trek.status)

    db.session.commit()
    return jsonify({'message': 'Trek Updated Successfully!'}), 200


@admin_bp.route('/treks/<int:trek_id>', methods=['DELETE'])
@role_required('admin')
def delete_trek(trek_id):
    trek = Trek.query.get(trek_id)
    if not trek:
        return jsonify({'message': 'Trek Not Found'}), 404

    # agar is trek pe koi booking already hai, to delete nahi karne dena
    # warna Booking table me trek_id orphan (bina matlab ka) reh jayega
    existing_booking = Booking.query.filter_by(trek_id=trek_id).first()
    if existing_booking:
        return jsonify({'message': 'Cannot Delete - Bookings Exist For This Trek'}), 400

    db.session.delete(trek)
    db.session.commit()
    return jsonify({'message': 'Trek Deleted Successfully!'}), 200


@admin_bp.route('/treks/<int:trek_id>/assign-staff', methods=['POST'])
@role_required('admin')
def assign_staff_to_trek(trek_id):
    data = request.get_json()
    staff_id = data.get('staff_id')

    trek = Trek.query.get(trek_id)
    if not trek:
        return jsonify({'message': 'Trek Not Found'}), 404

    staff = StaffProfile.query.get(staff_id)
    if not staff:
        return jsonify({'message': 'Staff Not Found'}), 404

    # duplicate check - same staff same trek pe dobara assign na ho
    existing = TrekStaff.query.filter_by(staff_id=staff_id, trek_id=trek_id).first()
    if existing:
        return jsonify({'message': 'Staff Already Assigned To This Trek'}), 400

    new_assignment = TrekStaff(staff_id=staff_id, trek_id=trek_id)
    db.session.add(new_assignment)
    db.session.commit()

    return jsonify({'message': 'Staff Assigned Successfully!'}), 201


@admin_bp.route('/treks/<int:trek_id>/staff', methods=['GET'])
@role_required('admin')
def get_staff_for_trek(trek_id):
    # is trek pe abhi kaun-kaun assigned hai, ye dikhane ke liye
    assignments = TrekStaff.query.filter_by(trek_id=trek_id).all()
    result = []

    for a in assignments:
        result.append({
            'trek_staff_id': a.id,
            'staff_id': a.staff.id,
            'username': a.staff.user.name
        })

    return jsonify(result), 200


@admin_bp.route('/trek-staff/<int:trek_staff_id>', methods=['DELETE'])
@role_required('admin')
def remove_staff_from_trek(trek_staff_id):
    # galti se assign ho gaya to remove karne ka option bhi de rahe hai
    assignment = TrekStaff.query.get(trek_staff_id)
    if not assignment:
        return jsonify({'message': 'Assignment Not Found'}), 404

    db.session.delete(assignment)
    db.session.commit()
    return jsonify({'message': 'Staff Removed From Trek'}), 200


@admin_bp.route('/users', methods=['GET'])
@role_required('admin')
def get_all_users():
    # role='trekker' filter laga rahe hai, kyunki staff/admin alag se already dikhte hai
    users = User.query.filter_by(role='trekker').all()
    result = []

    for user in users:
        result.append({
            'id': user.id,
            'name': user.name,
            'email': user.email,
            'is_active': user.is_active,
            'booking_count': len(user.bookings)
            # user.bookings - models.py me already relationship hai, total bookings count nikal liya
        })

    return jsonify(result), 200


@admin_bp.route('/users/<int:user_id>/toggle-status', methods=['PATCH'])
@role_required('admin')
def toggle_user_status(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'message': 'User Not Found'}), 404

    # not user.is_active - jo bhi current value hai uska opposite kar do
    # True tha to False, False tha to True - simple toggle
    user.is_active = not user.is_active
    db.session.commit()

    status = 'Deactivated' if not user.is_active else 'Activated'
    return jsonify({'message': f'User {status} Successfully!'}), 200


@admin_bp.route('/staff/<int:staff_id>/toggle-status', methods=['PATCH'])
@role_required('admin')
def toggle_staff_status(staff_id):
    staff = StaffProfile.query.get(staff_id)
    if not staff:
        return jsonify({'message': 'Staff Not Found'}), 404

    # staff.user se uska User row mil jayega (one-to-one relationship hai)
    staff.user.is_active = not staff.user.is_active
    db.session.commit()

    status = 'Deactivated' if not staff.user.is_active else 'Activated'
    return jsonify({'message': f'Staff {status} Successfully!'}), 200