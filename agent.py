import yaml


def load_fleet(path="fleet.yaml"):
    with open(path) as handle:
        return yaml.safe_load(handle)


def main():
    fleet = load_fleet()
    total = sum(site["screens"] for site in fleet["client_sites"])
    print(f"{fleet['vendor']}: {len(fleet['client_sites'])} sites, {total} screens, checking in to {fleet['api_base']}")


if __name__ == "__main__":
    main()
