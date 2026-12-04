# Mr Robot CTF — Writeup (TryHackMe)

Documentation pas à pas de la résolution de la room **Mr Robot CTF** sur **TryHackMe**, ayant pour objectif de retrouver les **3 clés** (`key-1-of-3.txt`, `key-2-of-3.txt`, `key-3-of-3.txt`).

<p align="center">
  <img src="MR%20Robot.png" alt="Mr Robot fsociety" width="240" />
</p>

## Informations générales

- **Plateforme** : TryHackMe (*Mr Robot CTF*)
- **Cibles observées** : `10.130.167.185` (puis `10.130.134.182`)
- **CMS** : WordPress `4.3.1` (thème *Twenty Fifteen*)
- **Ressources présentes dans le dépôt** : [`fsocity.dic`](fsocity.dic), [`MR Robot.png`](MR%20Robot.png), [`IMG/`](IMG/)
- **Clés récupérées** :
  - **Key 1** : `073403c8a58a1f80d943455fb30724b9`
  - **Key 2** : `822c73956184f694993bede3eb39f959`
  - **Key 3** : `04787ddef27c3dee1ee161b21670b4e4`

---

## 1. Reconnaissance — Scan Nmap & Énumération Web

On commence par un scan complet des ports TCP avec détection des versions et scripts par défaut :

```bash
sudo nmap -T4 -sV -p- -A 10.130.167.185
```

Services ouverts identifiés :
- **`22/tcp`** : `ssh` — `OpenSSH 8.2p1 Ubuntu`
- **`80/tcp`** : `http` — `Apache httpd`
- **`443/tcp`** : `ssl/http` — `Apache httpd`

![Scan Nmap complet sur 10.130.167.185](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20000819.png)

L'accès à `http://10.130.167.185/` affiche une interface interactive sur le thème *fsociety*.

![Page d'accueil interactive fsociety](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20001026.png)

L'énumération des répertoires web met en évidence une installation **WordPress** (`/wp-login`, `/wp-admin`, `/wp-content`), ainsi que `/license` et `/robots.txt`.

![Énumération des répertoires web](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20001353.png)

---

## 2. Clé 1 (`key-1-of-3.txt`) & `robots.txt`

Le fichier `http://10.130.167.185/robots.txt` référence deux fichiers : `fsocity.dic` et `key-1-of-3.txt`.

![Contenu de robots.txt](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20001445.png)

La lecture de `/key-1-of-3.txt` donne la **1re clé** : `073403c8a58a1f80d943455fb30724b9`.

![Lecture de key-1-of-3.txt](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20001523.png)

---

## 3. Découverte des identifiants WordPress (`/license`)

L'inspection du code HTML de `http://10.130.167.185/license` révèle une chaîne encodée en Base64 : `ZWxsaW90OkVSMjgtMDY1Mg==`.

![Inspection HTML de la page /license](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20002137.png)

Le décodage dans **CyberChef** (*From Base64*) fournit les identifiants :
- **Utilisateur** : `elliot`
- **Mot de passe** : `ER28-0652`

![Décodage Base64 dans CyberChef](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20003445.png)

---

## 4. Accès à l'administration WordPress & Shell distant

On s'authentifie sur `/wp-login` avec `elliot` / `ER28-0652` pour accéder au tableau de bord WordPress (`/wp-admin/`).

![Page de connexion WordPress](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20003754.png)

![Tableau de bord WordPress](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20005817.png)

Depuis *Appearance → Editor*, l'éditeur de thèmes permet de modifier les fichiers PHP du thème *Twenty Fifteen* (`404.php`, `archive.php`).

![Éditeur de thèmes WordPress](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20010359.png)

![Préparation du template PHP via Reverse Shell Generator](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20011004.png)

![Mise à jour du fichier archive.php dans l'éditeur de thèmes](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20022841.png)

Après mise en écoute avec Netcat (`nc -lvnp 1234`) et visite de la page modifiée, une session shell est obtenue sous le compte `daemon`.

![Mise en écoute Netcat](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20023538.png)

![Exécution du template archive.php](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20023627.png)

![Erreur 404 lors d'un test précédent sur 404.php](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20025124.png)

![Session shell obtenue en tant que daemon](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20025139.png)

---

## 5. Mouvement latéral vers `robot` & Clé 2 (`key-2-of-3.txt`)

L'exploration de `/home/robot` montre deux fichiers : `key-2-of-3.txt` (illisible par `daemon`) et `password.raw-md5`.

![Exploration du système de fichiers](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20030044.png)

La lecture de `password.raw-md5` révèle le hash MD5 : `robot:c3fcd3d76192e4007dfb496cca67e13b`.

![Lecture de password.raw-md5](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20030101.png)

Le hash MD5 correspond au mot de passe `abcdefghijklmnopqrstuvwxyz` (vérifié sur CrackStation).

![Résolution du hash MD5 sur CrackStation](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20030206.png)

En passant sur l'utilisateur `robot` (`su robot`), on peut lire `/home/robot/key-2-of-3.txt` pour obtenir la **2e clé** : `822c73956184f694993bede3eb39f959`.

![Passage sur l'utilisateur robot et lecture de key-2-of-3.txt](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20030317.png)

---

## 6. Élévation de privilèges (`root`) & Clé 3 (`key-3-of-3.txt`)

L'énumération des binaires avec bit SUID met en évidence `/usr/local/bin/nmap` (Nmap `3.81`), qui dispose d'un mode interactif permettant de lancer un shell avec privilèges `root` (`nmap --interactive`, puis `!sh`).

![Élévation de privilèges root via nmap --interactive](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20031038.png)

Dans `/root`, la lecture de `key-3-of-3.txt` permet de récupérer la **3e clé** : `04787ddef27c3dee1ee161b21670b4e4`.

![Lecture de /root/key-3-of-3.txt en tant que root](IMG/Capture%20d%27%C3%A9cran%202026-11-29%20031126.png)
