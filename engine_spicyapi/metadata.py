PROVIDER_NAME = "SpicyAPI"
PROVIDER_HOMEPAGE = "https://spicyapi.ai"
PLATFORM = "spicyapi"
API_KEY_ENV_VAR = "SPICY_API_KEY"
API_KEY_PATTERN = r"^sk-spicy-"
# Where the provider can be reached and paid for: distinct values from {"global", "china"}.
SERVICE_REGIONS = ("global",)
# Distinct two-letter upper-case ISO 3166-1 codes of countries the provider refuses.
REFUSED_COUNTRIES: tuple[str, ...] = ()
