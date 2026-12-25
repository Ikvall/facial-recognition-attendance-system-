import shutil
import tkinter as tk
from tkinter import messagebox
import cv2
import customtkinter as ct
from PIL import Image
from config import FACES
from face_mesh import show_face_mesh


class AttendanceSystemGUI:
    def __init__(self, db, recognition, trainer, registration):
        self.db, self.recognition = db, recognition
        self.trainer, self.registration = trainer, registration
        
        ct.set_appearance_mode('dark')
        ct.set_default_color_theme('green')
        self.app = ct.CTk()
        self.app.title('Attendance system')
        self.app.geometry('430x180')
        self.app.protocol('WM_DELETE_WINDOW', self.close)
        self.camera = None
        self.after_id = None
        self.registration_window = None
        self.preview = None
        self.records = None
        ct.CTkLabel(self.app, text='Attendance system', font=('Bahnschrift Light', 22)).pack(pady=15)
        buttons = ct.CTkFrame(self.app, fg_color='#112601')
        buttons.pack(pady=10)
        ct.CTkButton(buttons, text='FACE MESH', command=self.face_mesh).pack(side='left', padx=10, pady=8)
        ct.CTkButton(buttons, text='REGISTRATION', command=self.open_registration).pack(side='left', padx=10, pady=8)

    def open_camera(self):
        if self.camera is None:
            self.camera = cv2.VideoCapture(0)
            if not self.camera.isOpened():
                self.camera.release()
                self.camera = None
                raise RuntimeError('Webcam could not be opened.')

    def stop_camera(self):
        if self.after_id is not None and self.registration_window is not None:
            try:
                self.registration_window.after_cancel(self.after_id)
            except tk.TclError:
                pass
        self.after_id = None
        if self.camera is not None:
            self.camera.release()
            self.camera = None

    def open_registration(self):
        if self.registration_window is not None and self.registration_window.winfo_exists():
            self.registration_window.focus()
            return
        win = ct.CTkToplevel(self.app)
        self.registration_window = win
        win.title('Register new student')
        win.geometry('1000x650')
        win.protocol('WM_DELETE_WINDOW', self.close_registration)
        left = ct.CTkFrame(win, fg_color='#233025')
        left.pack(side='left', fill='y', padx=12, pady=12)
        ct.CTkLabel(left, text='Registration', font=('Bahnschrift Light', 22)).pack(pady=12)
        ct.CTkLabel(left, text='Full name').pack()
        self.fullname = ct.CTkEntry(left, width=220)
        self.fullname.pack(pady=5)
        ct.CTkLabel(left, text='Code').pack()
        self.code = ct.CTkEntry(left, show='*', width=220)
        self.code.pack(pady=5)
        ct.CTkButton(left, text='Confirm registration', command=self.submit).pack(pady=12)
        ct.CTkLabel(left, text='Attendance record', font=('Bahnschrift Light', 18)).pack(pady=8)
        self.records = ct.CTkScrollableFrame(left, width=250, height=250)
        self.records.pack(padx=8, pady=8)
        right = ct.CTkFrame(win)
        right.pack(side='right', expand=True, fill='both', padx=12, pady=12)
        ct.CTkLabel(right, text='Student recognition', font=('Bahnschrift Light', 20)).pack(pady=8)
        self.preview = ct.CTkLabel(right, text='Position yourself in front of the camera')
        self.preview.pack(expand=True)
        self.refresh_records()
        try:
            self.open_camera()
            self.update_frame()
        except Exception as exc:
            messagebox.showerror('Webcam', str(exc))

    def update_frame(self):
        if self.camera is None or self.registration_window is None or not self.registration_window.winfo_exists():
            return
        ok, frame = self.camera.read()
        if ok:
            frame, changed = self.recognition.annotate(frame, self.db)
            if changed:
                self.refresh_records()
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = ct.CTkImage(light_image=Image.fromarray(rgb), dark_image=Image.fromarray(rgb), size=(600, 440))
            self.preview.configure(image=image, text='')
            self.preview.image = image
        self.after_id = self.registration_window.after(60, self.update_frame)

    def refresh_records(self):
        if self.records is None or not self.records.winfo_exists():
            return
        for widget in self.records.winfo_children():
            widget.destroy()
        for name, present in self.db.all_students():
            ct.CTkLabel(self.records, text=f'{name}: {"Present" if present else "Absent"}').pack(anchor='w', pady=3)

    def submit(self):
        name, code = self.fullname.get().strip(), self.code.get().strip()
        try:
            role = self.registration.validate(name, code)
            if role == 'admin':
                self.open_admin()
                return
            if self.db.exists(name):
                messagebox.showinfo('Registration', 'Student already registered.')
                return
            # Release the GUI webcam before capture to avoid competing camera reads.
            self.stop_camera()
            camera = cv2.VideoCapture(0)
            try:
                if not camera.isOpened():
                    raise RuntimeError('Webcam could not be opened for capture.')
                count = self.registration.register(name, camera)
            finally:
                camera.release()
            messagebox.showinfo('Registration', f'Registered {name} with {count} face images.')
            self.refresh_records()
        except Exception as exc:
            messagebox.showerror('Registration', str(exc))
        finally:
            self.code.delete(0, 'end')
            if self.registration_window is not None and self.registration_window.winfo_exists() and self.camera is None:
                try:
                    self.open_camera()
                    self.update_frame()
                except Exception as exc:
                    messagebox.showerror('Webcam', str(exc))

    def open_admin(self):
        win = ct.CTkToplevel(self.app)
        win.title('Admin')
        win.geometry('330x230')
        ct.CTkLabel(win, text='Admin controls', font=('Bahnschrift Light', 20)).pack(pady=10)
        ct.CTkButton(win, text='Reset attendance', command=self.reset).pack(pady=8)
        entry = ct.CTkEntry(win, placeholder_text='Student name')
        entry.pack(pady=8)
        ct.CTkButton(win, text='Remove student', command=lambda: self.remove(entry.get().strip())).pack(pady=8)

    def reset(self):
        self.db.reset()
        self.refresh_records()
        messagebox.showinfo('Attendance', 'Attendance reset.')

    def remove(self, name):
        if not self.db.exists(name):
            messagebox.showwarning('Remove', 'Student not found.')
            return
        if not messagebox.askyesno('Remove', f'Delete {name} and their stored face images?'):
            return
        try:
            folder = FACES / name
            if folder.is_dir():
                shutil.rmtree(folder)
            self.db.remove(name)
            self.trainer.train()
            self.refresh_records()
            messagebox.showinfo('Remove', f'{name} removed.')
        except Exception as exc:
            messagebox.showerror('Remove', f'Could not complete removal: {exc}')

    def close_registration(self):
        self.stop_camera()
        if self.registration_window is not None:
            self.registration_window.destroy()
        self.registration_window = None
        self.records = None

    def face_mesh(self):
        self.stop_camera()
        try:
            show_face_mesh()
        except Exception as exc:
            messagebox.showerror('Face Mesh', str(exc))
        finally:
            if self.registration_window is not None and self.registration_window.winfo_exists():
                try:
                    self.open_camera()
                    self.update_frame()
                except Exception as exc:
                    messagebox.showerror('Webcam', str(exc))

    def close(self):
        self.stop_camera()
        self.db.close()
        self.app.destroy()

    def run(self):
        self.app.mainloop()
