# Endgame Trainer — Writeup (TryHackMe)

Documentation pas à pas de la résolution du challenge **Endgame Trainer** en utilisant **Burp Suite Repeater** pour envoyer directement le coup gagnant à l'API (`POST /api/move`).
<img width="225" height="225" alt="image" src="https://github.com/user-attachments/assets/80218046-c99f-4940-9b55-d31962037012" />

## Informations générales

- **Cible** : `http://10.128.168.49` (*Endgame Trainer*)
- **Stack observée** : Express (`X-Powered-By: Express`)
- **Outil utilisé** : Burp Suite Community Edition (`v2026.2.3`) — *Repeater*
- **Flag** : `THM{cl13nt_s1d3_ch3ckm4t3}`

---

## 1. Observation de la position initiale

L'application web affiche un échiquier en mode **Mate-in-one · White to move** :

- **Blancs** : Roi en `g1`, pions en `f2`, `g2`, `h2`, Tour en `a1`
- **Noirs** : Roi en `g8`, pions en `f7`, `g7`, `h7`

Le coup de mat du couloir en un coup est le déplacement de la tour de **`a1` vers `a8`**.

![Vue de l'application Endgame Trainer dans Firefox](Capture%20d%27%C3%A9cran%202026-11-30%20144107.png)

![Zoom sur l'échiquier Endgame Trainer — Mate-in-one](Capture%20d%27%C3%A9cran%202026-11-30%20144812.png)

---

## 2. Interception et analyse de la requête API

En observant le trafic dans **Burp Suite** (*Repeater*), on constate que les coups sont envoyés au serveur via une requête `POST /api/move` au format JSON :

```http
POST /api/move HTTP/1.1
Host: 10.128.168.49
Content-Type: application/json

{
  "from": "a1",
  "to": "a7"
}
```

![Requête POST /api/move dans Burp Suite Repeater avec le coup a1 vers a7](Capture%20d%27%C3%A9cran%202026-11-30%20144756.png)

---

## 3. Modification du coup dans Burp Suite Repeater

Dans l'onglet **Repeater**, on modifie le champ `"to"` pour jouer directement le coup de mat `a1` → `a8` :

```json
{
  "from": "a1",
  "to": "a8"
}
```

![Modification de la payload JSON dans Burp Suite Repeater vers a1 -> a8](Capture%20d%27%C3%A9cran%202026-11-30%20144833.png)

---

## 4. Réponse du serveur et récupération du flag

L'envoi de la requête retourne une réponse `HTTP/1.1 200 OK` confirmant l'échec et mat (`"status": "checkmate"`) ainsi que le flag :

```json
{
  "ok": true,
  "move": "a1a8",
  "fen": "R5k1/5ppp/8/8/8/8/5PPP/6K1 b - - 1 1",
  "status": "checkmate",
  "turn": "b",
  "winner": "white",
  "flag": "THM{cl13nt_s1d3_ch3ckm4t3}"
}
```

![Réponse HTTP 200 OK dans Burp Suite contenant le checkmate et le flag](Capture%20d%27%C3%A9cran%202026-11-30%20144850.png)
