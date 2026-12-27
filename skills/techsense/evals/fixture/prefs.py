def update(profile, patch):
    return {key: patch.get(key) or value for key, value in profile.items()}
