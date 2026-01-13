from app import app, db
from models import Episode, Guest, Appearance

def seed_database():
    with app.app_context():
        # Clear existing data
        Appearance.query.delete()
        Episode.query.delete()
        Guest.query.delete()
        
        # Create guests
        guests_data = [
            {'name': 'Michael J. Fox', 'occupation': 'actor'},
            {'name': 'Sandra Bernhard', 'occupation': 'Comedian'},
            {'name': 'Tracey Ullman', 'occupation': 'television actress'},
            {'name': 'Tom Hanks', 'occupation': 'actor'},
            {'name': 'Julia Roberts', 'occupation': 'actress'},
        ]
        
        guests = []
        for guest_data in guests_data:
            guest = Guest(**guest_data)
            guests.append(guest)
            db.session.add(guest)
        
        db.session.commit()
        
        # Create episodes
        episodes_data = [
            {'date': '1/11/99', 'number': 1},
            {'date': '1/12/99', 'number': 2},
            {'date': '1/13/99', 'number': 3},
            {'date': '1/14/99', 'number': 4},
            {'date': '1/15/99', 'number': 5},
        ]
        
        episodes = []
        for episode_data in episodes_data:
            episode = Episode(**episode_data)
            episodes.append(episode)
            db.session.add(episode)
        
        db.session.commit()
        
        # Create appearances
        appearances_data = [
            {'rating': 4, 'episode_id': 1, 'guest_id': 1},
            {'rating': 5, 'episode_id': 1, 'guest_id': 2},
            {'rating': 3, 'episode_id': 2, 'guest_id': 3},
            {'rating': 5, 'episode_id': 2, 'guest_id': 1},
            {'rating': 4, 'episode_id': 3, 'guest_id': 4},
            {'rating': 5, 'episode_id': 3, 'guest_id': 5},
            {'rating': 2, 'episode_id': 4, 'guest_id': 2},
            {'rating': 4, 'episode_id': 4, 'guest_id': 3},
            {'rating': 5, 'episode_id': 5, 'guest_id': 1},
        ]
        
        for appearance_data in appearances_data:
            appearance = Appearance(**appearance_data)
            db.session.add(appearance)
        
        db.session.commit()
        print("Database seeded successfully!")

if __name__ == '__main__':
    seed_database()
