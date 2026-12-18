from match.data import load_profiles, load_tags
from match.model import best_matches

ME = {"name": "Eu", "tags": ["IA", "programacao", "rock", "jogar", "filmes"]}


def main():
    tags = load_tags()
    profiles = load_profiles()
    print(f"{len(tags)} tags, {len(profiles)} perfis carregados")

    try:
        matches = best_matches(ME, profiles, tags)
    except NotImplementedError:
        print("Falta implementar o modelo em match/model.py")
        return

    for profile, score in matches:
        print(f"{score:.2f}  {profile['name']}")


if __name__ == "__main__":
    main()
