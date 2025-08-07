from app.db.session import SessionLocal
from app.models.building import Building
from app.models.organization import Organization
from app.models.phone import Phone
from app.models.activity import Activity , OrganizationsActivities

import random 

def fillDb():
    db = SessionLocal()

    try: 
        building1 = Building(
            adress = 'улица пушук3123131ина домсывсыв колотушкина' , 
            longitude = 14.828 , 
            latitude = 15.76
        )
        building2 = Building(
            adress = 'улица ильи гарм312313ашау32у3 дом колотушкина' , 
            longitude = 14.818 , 
            latitude = 15.716
        )
        db.add_all([building1 , building2])
        db.commit()


        org1  = Organization(
            name="компания 123", 
            building = building1
        )
        db.add_all([org1])
        db.commit()

        org6 = db.get(Organization , 6)
        phone = Phone(
            phone='8921336х6334647' , 
            organization = org6
        )
        db.add_all([phone])
        db.commit()


        print(org6.phones)
        
    except Exception as e: 
        print(e)




def addActivity(name: str, parent_id: int = None):
    db = SessionLocal()
    try:
        # Если передан parent_id, находим родительскую активность
        parent = db.get(Activity, parent_id) if parent_id else None
        # Определяем уровень вложенности
        level = parent.level + 1 if parent else 1
        
        # Создаем новую активность
        new_activity = Activity(
            name=name,
            parent=parent,
            level=level
        )
        print(new_activity)
        
        db.add(new_activity)
        db.commit()
        print(f"Добавлена активность: {name} (ID: {new_activity.id})")
        return new_activity
    except Exception as e:
        db.rollback()
        print(f"Ошибка при добавлении активности: {e}")
        return None
    finally:
        db.close()

def get(id):
    db = SessionLocal()
    activity = db.get(Activity , id)
    print('дети' + activity.children[0].name)
    print('родитель' + activity.parent.name)


get(7)