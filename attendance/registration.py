from pathlib import Path
from config import FACES, STUDENT_CODE, ADMIN_NAME, ADMIN_CODE


class StudentRegistration:
    def __init__(self, db, trainer):
        self.db, self.trainer = db, trainer

    def validate(self, name, code):
        if not name or not code:
            raise ValueError('Enter a name and code.')
        if name == ADMIN_NAME:
            if code == ADMIN_CODE:
                return 'admin'
            raise ValueError('Incorrect admin code.')
        if code != STUDENT_CODE:
            raise ValueError('Incorrect student code.')
        if name in ('.', '..') or '/' in name or '\\' in name or Path(name).name != name:
            raise ValueError('Name contains invalid path characters.')
        return 'student'

    def register(self, name, camera):
        if self.db.exists(name):
            raise ValueError('Student already registered.')
        count = self.trainer.capture(name, camera)
        if count < 10:
            raise ValueError(f'Only {count} face images captured; at least 10 required.')
        self.db.add(name)
        self.trainer.train()
        return count
