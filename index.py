import json


FONTS = {
    "classic_mojang": {
        "default_format": "username",
        "mapping": {
            #this doesnt actually work, its just an example for username support
            "A": "MHF_AlphabetA",
            "B": "MHF_AlphabetB",
            "C": "MHF_AlphabetC",
        }
    },
    #rainbow letters font
    "rainbow_letters": {
        #allows for custom textures
        "default_format": "base64",

        # Mapping: <letter/character, texture value found on (for example) https://minecraft-heads.com/
        "mapping": {
            "Z": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvOWEyNGIwZjZjMTg0ZmYxNzM2ODZjN2QxMjhkZjUzNmQxMGI3MjgwZjgwMDg2MzZhNTU0NmYxYzc3NzIzNDM1NCJ9fX0=",
            "Y": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMWFkMzBlOWUyNTcwNWM1MWI4NDZlNzRlNzc3OTYyM2I2OWMwNzQ0NjQ1ZGEwMDA0ZDRkYjBmZTQ2MzM2ZmY4ZSJ9fX0=",
            "X": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNTVkNWM3NWY2Njc1ZWRjMjkyZWEzNzg0NjA3Nzk3MGQyMjZmYmQ1MjRlN2ZkNjgwOGYzYTQ3ODFhNTQ5YjA4YyJ9fX0=",
            "V": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZmEzZmE5MTZiNWU1OTE1ZTAyNmI5MWIyNjQ1NDQzOThmZjAyZDFlZWRlNzYzMGJjODE1OGYzYTY2M2NhMDJhZCJ9fX0=",
            "U": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZTgwNjBmYWVjNDUwOTdlZWZhNjgwODhhNWMwNzY1Nzc0MzQyNmUwNDUzZjhiNjZjZjI2YjgzOWMwNDg2NGMwMCJ9fX0=",
            "T": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYjk0YWMzNmQ5YTZmYmZmMWM1NTg5NDEzODFlNGRjZjU5NWRmODI1OTEzZjZjMzgzZmZhYTcxYjc1NmE4NzVkMyJ9fX0=",
            "W": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMjMzMjRkMWZhMDcwY2Y2OThmMmJlNTM5ZDY5ZmY0MzhhYWE2YjFmNDk0YzVlMDEzYzdlZTlkOWMzM2ViODNjMCJ9fX0=",
            "Q": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYTRkNzQ2ZTdlMzUzNGU3Mjk5NTZmMWEwNDc1NzgzMmZhM2JmOWUyZDE0ZWY2ZDBkYjhkY2ZjNGUyMTUzMjMzOCJ9fX0=",
            "S": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZGNkN2QxNGM2ZGI4NDFlNTg2NDUxMWQxNmJhNzY3MGIzZDIwMzgxNDI0NjY5ODFmZWIwNWFmYzZlNWVkYzZjYiJ9fX0=",
            "R": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNTU4MjdmNDVhYWU2NTY4MWJiMjdlM2UwNDY1YWY2MjI4ZWQ2MjkyYmI2M2IwYTc3NjQ1OTYyMjQ3MjdmOGQ4MSJ9fX0=",
            "P": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYjU1MzE0MWFhYmU4OWE4YTU4MDRhMTcyMTMzYjQzZDVkMGVlMDU0OWNjMTlkYjAzODU2ODQwNDNjZmE5NDZhNSJ9fX0=",
            "O": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMzUzODViMDVlN2FmNTQ2MzViMTBmMDJjZGIwMDQ1NjcyYzkxYzcyNGNmMTY0ZTUxOTNhNGY3YmU3MjkyZmYzMCJ9fX0=",
            "N": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZTcxM2QyNjAxZTM1MjQyZDM1MDE4Y2VjZTNiMzRjNjFiZjUwMDFmNWRiZDc0NjNhNGM1NTg3YWMzNjViM2QxZiJ9fX0=",
            "L": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMjA2YmM0MTdlM2MwNmIyMjczNWQ1MzlmOWM2YzhmZDdjMWVmZDE5MjM2ZTJjMzgxNTM0MDUxZDlkNmJlZTgwNCJ9fX0=",
            "K": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYjM3ZTUxY2UwZDRjOGVhZGY2NzU5NDFhNDVlMTBiOTI4ZTQzZDIyZWFiNTM5YWM4ODZlZGJmNDBiYjg3ZWMwZiJ9fX0=",
            "J": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZWIwNjBiYmU0ZDZkNjAxNDY5YjQ5ZTEwNTI1M2ViYWUwNTI5MzA5OGE5NzRiNmYyZDU2ODRmOTQxY2E1YTVmYyJ9fX0=",
            "I": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvODRiY2M5NTMxYWRlMmUwNjM5YTZhZTAzYzc4YmMwN2ExYTliZTYwZmM2ZjNlM2ZlMzkzNzBmYjU2YzZiNTk3NiJ9fX0=",
            "H": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZGNhMjRhYzhjMTNkMjE3MjBmZjVhY2JmMmVlZTcyNzBjNWIzNjYyMzgzMjA4ZGI5MzcyMWQwNTQ5YjQ1YjllNSJ9fX0=",
            "M": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMWQ3MTYyNTZkNzI3YmExZGYxOGY4MjZmMTE5MDUxYzMzYTM5NDIwOWE5NWJlODM3Y2NmNmZhZTllZTZiODcxYiJ9fX0=",
            "G": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNWMxYThmYzhlYTQ1ZDc0NDMwNzkxNmViNTBkZGNhNWU0MDA2NWEzNDYxYThlNDY5NDkwNDM5ZjllMjRmNGYyNCJ9fX0=",
            "E": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYjc3MTY1YzlkYjc2M2E5YWNkMTNjMDYyMjBlOTJkM2M5NzBkZmEzNmRhYzU2ZTU5NTdkMDJkMzZmNWE5ZjBiOCJ9fX0=",
            "D": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNmIzMWI3OWUzODBkZjMxZDVhNGQ2NDliMWFlOWZjMDIwNjdkN2U5OTQ4NzEyMmQwNGQ2ZDZhYjdmN2RlNjE4MSJ9fX0=",
            "C": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYjJlNTk0ZWExNTQ4NmViMTkyNjFmMjExMWU5NTgzN2FkNmU5YTZiMWQ1NDljNzBlY2ZlN2Y4M2U0MTM2MmI1NyJ9fX0=",
            "B": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZTExMzFhY2E1ZmNmZTZlNThmNjE2ZmY4YmVmZDAyNzQxNmZlNmI5OGViNWVjNjQyZTAzNWVkODMzOTYwN2JmMCJ9fX0=",
            "A": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYTUxN2I0ODI5YjgzMTkyYmQ3MjcxMTI3N2E4ZWZjNDE5NjcxMWU0MTgwYzIyYjNlMmI4MTY2YmVhMWE5ZGUxOSJ9fX0=",
            "F": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvODQ0MmIwNjZlMGU1ZTA5YTZlNmJiOTk4OWNjMjc0NTFmMmJkNzhmYjBkYzcyMTA4YWE5NDBmYzlkYjFjMjRlMSJ9fX0=",
            "1": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZDliMzAzMDNmOTRlN2M3ODVhMzFlNTcyN2E5MzgxNTM1ZGFmNDc1MzQ0OWVhNDFkYjc0NmUxMjM0ZTlkZDJiNSJ9fX0=",
            "2": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZTNjYTdkN2MxNTM0ZGM2YjllZDE2NDdmOTAyNWRkZjI0NGUwMTA3ZGM4ZGQ0ZjRmMDg1MmM4MjA4MWQ2MzUwZSJ9fX0=",
            "3": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMTk1ZTFlMmZiMmRlN2U2Mjk5YTBmNjFkZGY3ZDlhNmQxMDFmOGQ2NjRmMTk1OWQzYjY3ZGNlOGIwNDlhOGFlMSJ9fX0=",
            "4": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMzgzOWVhZjllZTA3NjcwNjA3ZDNkYTRkNmMxZDMwZmU1OWRiNTY0NThmYWQ1ZjU1YjU0MTJkNTZiM2RlYjU1OSJ9fX0=",
            "5": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZTgxNDBlYzQ4NDU2MzFhODlmZmU4MzQ0YWU5OGQxMDQ5YjgyYzIxNTkzOTMyOTBiZDM4YThhMDA4NDY1YjNkOSJ9fX0=",
            "6": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvOGViZjliNmE2YzRlYjBjYmZkMGEzZDM3YzM0YzQ1ODYwNjgxZjEzZjcyNzBmMTMzN2ZkMTM2YTcwMTE4OThmMCJ9fX0=",
            "7": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNjRjMmQ2Y2JkZmYwMGI5N2FmN2Y4Y2ZlODc2N2ZkODdjZDY1NjM5YWJkZjgzZWMxMDM5YTQ2NDE1ZTY5ZTM5OCJ9fX0=",
            "8": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYmQyNzkxNzUyZjY3YTY0NTBiOTc1ZDM1NzQxMjM1NmIwYTk5ZTM1NTVlNjdlYmRhZDJkNDAzMjYxMjliZGRhNCJ9fX0=",
            "9": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNTE3MDc3YzBjNjhjNDk2OTFhYTcwNDQzOTRhYWI5MDgzODYzOTRjM2Q0N2FhZmM1N2IwNmI4ZTMyZDE2NTZmNSJ9fX0=",
            "0": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvM2I0NjhmNTU5OGFmN2M2NmYxYzFkNzM0NjVlYzMxZGNkNjdhODhkOTAwNTFiODk3ZGFkODRiYjM2MGIzMzc5OSJ9fX0=",
            "!": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYWMzYWFmMTEzN2U1NzgzY2UyNzE0MDJkMDE1YWM4MzUyOWUyYzNmNTNkOTFmNjlhYjYyOWY2YTk1NjVmZWU3OCJ9fX0=",
            "=": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNTczYTlkZTE0NWQwMTgwODY5MzJiZWU4OGNkZjc5YzFiNjJhNWNhNWYxNTlkYmExMDA5OGI2ZGQ4ODNlOWFhZCJ9fX0=",
            "+": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNWQ4NjA0YjllMTk1MzY3Zjg1YTIzZDAzZDlkZDUwMzYzOGZjZmIwNWIwMDMyNTM1YmM0MzczNDQyMjQ4M2JkZSJ9fX0=",
            "(": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMTgyMGEwZWYxOWZmMTM1ZGIxMGI3NWUyODI4MDI3YzI2NWE3ZDgzYTFmOTRlYjhkMGNhNjdjYmQyMDVmMTZkZiJ9fX0=",
            ")": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMTcwMDIzNjE2MTdkYWQ4ZTFiYTMyZThhMmI4NjkwM2NjYzQ1ODFkNDI0Y2YxMjhiZDQyNGM3YTg5ZjU2NmI5ZCJ9fX0=",
            ".": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYzY1NWVmNmNhNWIzZjg3ZGUzMTA5YmM0YjEyZmVjOTI0ZjZkMjczZDhhMGVkNTA0N2ZmMDdjZDZjYWE5NDAwMCJ9fX0=",
            "\\": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZjFlMWFkMjZmYzNkNWYxM2NjZDllMDFiYmJkYjE1N2MyNzE4OGU3ZDA1ZTZmMzg4NWIxOGM1OWYxMjQxNmY3ZCJ9fX0=",
            "?": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMTAzNWM1MjgwMzZiMzg0YzUzYzljOGExYTEyNTY4NWUxNmJmYjM2OWMxOTdjYzlmMDNkZmEzYjgzNWIxYWE1NSJ9fX0=",
            "&": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvZTkxNGQyZDYzNDE4MGU3MTJhZDliYzI1MmI0MjU1YWM3MGJiOWI4ZDQ0OTY2Y2ZhZmY5NzNmZWExYWRjYzlmMCJ9fX0=",
            "\"": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvODUwZTcyNDgwMDBjMDUwMWRjNDkwMGZlMmE5MTJiNzBkOGE0ZTQwZmQwMWUwMTFkMmFhM2E4YjFmYThmNTIzNyJ9fX0=",
            "}": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNzFhN2MzYTRhZWYxNDQ5NDM1NzQwNjMxZjAyZjI3MmRjZTBiZTdhZGQ2YmNmMDBiZWExN2Y4ZDQ4YWEzNTQxMyJ9fX0=",
            "{": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYTk5YThiZWQ2ZmZlNjYyY2M3MGYxMmY5MmQ4NmVmZGRlMWEwZDc5MzNhYTlhOGVjYjVmMjk1MmMxMDRiNDc2NCJ9fX0=",
            ";": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNzUyMmRlZjJmODQyMjE3NDc4OGU0NDRhNzE0YTk1MzVhYmJmN2VlMWI4NjMwYjAxZDU4MzBjOGY4YjA3NjI0ZiJ9fX0=",
            ",": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNmIxODUxNmRmODVlM2ExNDNiMDljZTgzZTAwMWQ5ZDQwMTZhMmQ3YTQ2ZGNhOTJjNGUzOTY3OTI2ODY4MDYzOCJ9fX0=",
            "%": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNjdkNmJlMWRjYTUzNTJhNTY5M2UyOWVhMzVkODA2YjJhMjdjNGE5N2I2NGVlYmJmNjMyYzk5OGQ1OTQ4ZjFjNCJ9fX0=",
            "'": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYTkyNzk2ZTM0ZmNmMzI5OWNiYzY5NGZkNWYwYzdkNmExZThiYzE0NGQyMWFlYTI0YmNiNmE3MGEzNjNmYWM0MiJ9fX0=",
            "[": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNTE3MDhmOTc3YThlMDU3NzExZjUzMTJhMTE5YTQyMWRkYmU1ZjdmODdkYTkxNGM3YjhlM2ZhM2QxYTY5ZTZmMyJ9fX0=",
            "]": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvMmYwOGMzMDY1OTVlNzAyY2RkNzRkNDUzZmZlMDk4NjlkMDRhODgxNTViMmY0MDgxODg0Yjc4ZDIxOTg3YjI1OCJ9fX0=",
            "_": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNjIzMzVlMTlhZDNmM2YwNjY2NTJmZmRmODI3ZTUwN2YzMDY4Y2E3NTE4MzIyMzgzYzQxY2Q3YzIxMzE3MTAwZSJ9fX0=",
            "/": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNTNhZDUyZTE3NDllYmQwNTZmMGFhMzNlMTE0ODZlNmRjMzEyYzJkYjc4NTRhMDRlZjcxODQ3NWEwOTg3YzVhMSJ9fX0=",
            ":": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNDlhNzkwM2ZlMTNhYmQwN2FjNTQ2YzhmNjdmMjU5YTJiMGYxNGM4NzM3NmRiNWRhZmNmY2I3OWYxNWQ0ZGE4NyJ9fX0=",
            "-": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNDgyYzIzOTkyYTAyNzI1ZDllZDFiY2Q5MGZkMDMwN2M4MjYyZDg3ZTgwY2U2ZmFjODA3ODM4N2RlMThkMDg1MSJ9fX0=",
            "#": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvYjQxNTY0YmZlYzNiZDNhZjAzNTU4ODIzYzYwZTBlMTllODlhMGJjNzdjNjRmNWI3YjI1ZjVjNDM1YTViMWY5YyJ9fX0=",
            " ": "eyJ0ZXh0dXJlcyI6eyJTS0lOIjp7InVybCI6Imh0dHA6Ly90ZXh0dXJlcy5taW5lY3JhZnQubmV0L3RleHR1cmUvNzJiNjczMjE5OWZhZjFiMjQ0NzcyNWU1NjgyOTA5MGZiY2ViNmMyYjUxNDk1Mzg2MmZmMDNjMTZiNTNmMzU5OSJ9fX0=",
        }
    }
}

def build_head_component(char: str, font_name: str) -> dict:

    font = FONTS.get(font_name, FONTS["classic_mojang"])
    mapping = font["mapping"]
    fmt = font["default_format"]
    

    lookup_char = char if char in mapping else char.upper()
    
    if lookup_char in mapping:
        data = mapping[lookup_char]
        
        if fmt == "username":
            return {"player": data, "color": "white"}
            
        elif fmt == "base64":
            return {
                "player": {
                    "properties": [
                        {
                            "name": "textures",
                            "value": data
                        }
                    ]
                }, "color": "white" # removes the possiblity of color warping in lore.
            }
            
    #returns normal letter if player head is not found.
    return char


def text_to_font_command(text: str, font_name: str, target: str = "@a") -> str:
    components = []
    
    for char in text:
        components.append(build_head_component(char, font_name))
            
    json_array = json.dumps(components, separators=(',', ':'))
    return f"/tellraw {target} {json_array}"


if __name__ == "__main__":
    print("--- Custom Font Player Head Generator ---")
    print("Available Fonts:")
    for name in FONTS.keys():
        print(f" - {name}")
        
    chosen_font = input("\nChoose a font: ").strip()
    if chosen_font not in FONTS:
        print("Font not found. Defaulting to 'rainbow_letters'.")
        chosen_font = "rainbow_letters"
        
    user_input = input("Enter your text message: ")
    
    command = text_to_font_command(user_input, chosen_font)
    
    print("\nCommand:")
    print(command)
