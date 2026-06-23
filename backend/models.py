from extensions import db
from datetime import datetime , timezone

class User(db.Model):

    __tablename__ = "user"

    id = db.Column(db.Integer , primary_key=True)
    name = db.Column(db.String(100) , nullable=False)
    email = db.Column(db.String(100) , nullable=False , unique=True)
    password = db.Column(db.String(100) , nullable=False)
    role = db.Column(db.String(100) , nullable=False)

    is_active = db.Column(db.Boolean , default=True)
    created_at = db.Column(db.DateTime , default=lambda: datetime.now(timezone.utc))

    # Reletionship
    staff_profile = db.relationship("StaffProfile" , back_populates="user" , uselist=False)
    bookings = db.relationship("Booking" , back_populates="trekker")

    # backpopulate se ham dono table se ek dusre ko accese kar sakte hai, aur hame extra code nahi likhna parega ki pahle query likh ke staffprofile ka user_id(foreignkey) nikalo phir dobara quey likh ke user se wo user_id uske id se match karke name fetch karo user ka
    # uselist = to make one-one relationship

    # note- dekho back_populates kya batata hai... to hame User aur StaffProfile me one-one relationship banai thi okay.. to hame User table me ek variable banaya Staff_profile ka aur StafProfile table me hamne user naam ka variable banaya... aab jab ham User table se StaffProfile ka relationship bana rhe hai to hame back_populates me ye batana hai ki akhir StaffProfile me mera kya naam hai...!!

class StaffProfile(db.Model):

    __tablename__ = "staff_profile"

    id = db.Column(db.Integer , primary_key=True)
    user_id = db.Column(db.Integer , db.ForeignKey("user.id") , unique=True)
    phone = db.Column(db.String(20))
    experience = db.Column(db.Integer)
    specilization = db.Column(db.String(100))
    bio = db.Column(db.Text)

    # Relationship
    user = db.relationship("User" , back_populates="staff_profile" , uselist=False)
    assigned_treks = db.relationship("TrekStaff" , back_populates="staff")

class Trek(db.Model):

    __tablename__ = "trek"

    id = db.Column(db.Integer , primary_key=True)
    name = db.Column(db.String(50) , nullable=False)
    description = db.Column(db.Text , nullable=False)
    location = db.Column(db.String(100) , nullable=False)
    difficulty = db.Column(db.String(20) , nullable=False)
    # difficulty = "Easy" / "Medium" / "Hard"
    duration_days = db.Column(db.Integer , nullable=False)
    total_slots = db.Column(db.Integer , nullable=False)
    available_slots = db.Column(db.Integer , nullable=False)
    price = db.Column(db.Float , nullable=False)
    status = db.Column(db.String(20) , default="Pending")
    # status = "Pending/Approved/Open/Closed/Completed"

    created_at = db.Column(db.DateTime , default=lambda:datetime.now(timezone.utc))

    # Rrlationships
    bookings = db.relationship("Booking" , back_populates='trek')
    assigned_staff = db.relationship("TrekStaff" , back_populates="trek")

class TrekStaff(db.Model):
    
    __tablename__ = "trek_staff"

    id = db.Column(db.Integer , primary_key=True)
    staff_id = db.Column(db.Integer , db.ForeignKey("staff_profile.id") , nullable=False)
    trek_id = db.Column(db.Integer , db.ForeignKey("trek.id") , nullable=False)
    
    trek = db.relationship("Trek" , back_populates="assigned_staff")
    staff = db.relationship("StaffProfile" , back_populates="assigned_treks")

class Booking(db.Model):

    __tablename__ = "booking"

    id = db.Column(db.Integer , primary_key=True)

    user_id = db.Column(db.Integer , db.ForeignKey("user.id") , nullable=False)
    trek_id = db.Column(db.Integer , db.ForeignKey("trek.id") , nullable=False)

    booking_date = db.Column(db.DateTime , default=lambda:datetime.now(timezone.utc))
    booking_status = db.Column(db.String(20) , default="Booked")
    # booking_status = "Booked" / "Cancelled" / "Completed"

    payment_status = db.Column(db.String(20) , default="Pending")
    # payment_status = "Pending" / "Paid"

    # For unique Bookings
    __table_args__ = (
    db.UniqueConstraint('user_id', 'trek_id', name='unique_booking'),
    )
    # ye rule banayega ki database me user_id(User's id) and trek_id(Trek's id) ka combination unique hona chahiye

    # Relationship
    trekker = db.relationship("User" , back_populates="bookings")
    trek = db.relationship("Trek" , back_populates="bookings")