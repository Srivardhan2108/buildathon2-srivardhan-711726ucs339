# 🔎 Campus Lost & Found Board

> A Flask web app where students can post lost or found items on campus, filter listings, and mark items as claimed.

**Tool:** Flask · **Made by:** Srivardhan (711726ucs339) · **Event:** Buildathon 2

## ✨ Features
- Post lost or found items with location and contact details via a `POST` form
- Filter the live feed by **All**, **Lost**, or **Found** with active counters
- Toggle any post between active and **Claimed** using a dynamic `/claim/<id>` route

## ▶️ How to run
```powershell
# Install the library this project needs
pip install -r requirements.txt

# Start the web server, then open [http://127.0.0.1:8000](http://127.0.0.1:8000)
python app.py