from os import getenv
from dotenv import load_dotenv

load_dotenv()
que = {}
admins = {}

SESSION_NAME = getenv("SESSION_NAME", "session")
BOT_TOKEN = getenv("BOT_TOKEN", "8903177258:AAEsr5vVRLtrOFxAYER4KH0M7ANnkCLDUEQ")
THUMB_IMG = getenv("THUMB_IMG", "https://graph.org/file/fa5ccd7123f36f9e12592.jpg")
BOT_NAME = getenv("BOT_NAME", "GlobalMuzikBot")
API_ID = int(getenv("API_ID", "27205479"))
API_HASH = getenv("API_HASH", "3ba460c8d6ca2433ef84007c2bae87d7")
BOT_USERNAME = getenv("BOT_USERNAME", "GlobalMuzikBot") 

# Pluto isimleri ArdaMain konseptiyle güncellendi
SUPPORT_GROUP = getenv("SUPPORT_GROUP", "ArdaMainDestek")
PLAYLIST_NAME = getenv("PLAYLIST_NAME", "ArdaMainFm") 
ASSISTANT_NAME = getenv("ASSISTANT_NAME", "ArdaMain")
OWNER = getenv("OWNER", "ArdaMain")
PMPERMIT = getenv("PMPERMIT", "ENABLE")
DURATION_LIMIT = int(getenv("DURATION_LIMIT", "15"))

# Gönderdiğin Log Grup ID'si eklendi
PLAYLIST_ID = int(getenv("PLAYLIST_ID", "-1004419827113"))

# Gönderdiğin String Session buraya entegre edildi
STRING_SESSION = getenv("STRING_SESSION", "BAGfH2cANAUv6GlO9c8zxaZmtMyOFoKg5vq5ivlMH9qZfclp65se4KEtr-0R-cG2Qc2OgxQ7z7yWlAW7w6xX83pX9C_uWr5MzCsc9BnyM-vL8Oqm99h-CPEYx-Zn2steEaG3eKcCvtta5DM3Bj1Dd3g6K92RWq2Nlg4I4bZY_SRoyld6p3YSO21fw-GkwoMytps9w00-YORwT6C9B_3oyLk3LeeoPQ3fAqOWwD6UoIAp83VMwrXHdvyrtzsrYtzn_74PlZqasVhWJM3OkhrLC0RSwE_0YRaqeTH6MLAnPOey9ula0aLiLnJmbuNL26gVTYTWwlojmXWLTptQBz2ovl6iV3Bt6QAAAAHHxWarAA")

COMMAND_PREFIXES = list(getenv("COMMAND_PREFIXES", "/ ! .").split())
SUDO_USERS = list(map(int, getenv("SUDO_USERS", "5591074473").split()))
