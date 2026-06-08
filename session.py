# session.py
_session_utilisateur = None

def set_session(user):
    global _session_utilisateur
    _session_utilisateur = user

def get_session():
    return _session_utilisateur

def est_connecte():
    return _session_utilisateur is not None

def deconnecter():
    global _session_utilisateur
    _session_utilisateur = None