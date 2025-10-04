import requests
import inspect
import sys

config = {
    "prompt": "Given below are the list of tags describing a set of images that has been clustered together as a single story. could you identify the theme of the story form a meaningful and captivating title for the entire story and is no more than 3 words. Also, Generate short, intriguing alert message for the story that is positive, informative, and encourage user engagement.the alert message should not be more than 5 words.\n1. Prefix the word 'theme:' followed by the theme you have identified.\n2. Prefix the word 'title:' followed by the title you have formed.\n3. Prefix the word 'alert' followed by the alert you have formed.\n4. No other output or explanation should be provided.\n5. Ensure the title and alert messages are not associated with an ethnicity, religion, ritual, relationship, gender, weddings, birthday, baby shower, kid, child.\n Tags are {} ",
    "llm_model": "llama3.1:8b-instruct-q8_0",
    "prompt_system": "You are an AI assistant that follows instruction extremely well.\n Help as much as you can.",
    "max_tokens": 2048,
    "temperature": 1,
    "bad_words": [
        "bomb",
        "gun",
        "kill",
        "murder",
        "assault",
        "terrorist",
        "explosive",
        "attack",
        "abuse",
        "drugs",
        "violence",
        "weapon",
        "hate",
        "racist",
        "harass",
        "injure",
        "death",
        "suicide",
        "bully",
        "knife",
        "shoot",
        "hostage",
        "threat",
        "blood",
        "trafficking",
        "assassinate",
        "execute",
        "molest",
        "rape",
        "torture",
        "trauma",
        "genocide",
        "extort",
        "stab",
        "abduct",
        "poison",
        "anarchy",
        "arson",
        "extremist",
        "lynch",
        "corruption",
        "bribe",
        "fraud",
        "smuggle",
        "prostitution",
        "slavery",
        "incest",
        "pedophile",
        "pornography",
        "narcotic",
        "assailant",
        "firearm",
        "ammunition",
        "riot",
        "gang",
        "cartel",
        "massacre",
        "riot",
        "revolt",
        "disturbance",
        "malice",
        "negligent",
        "subversive",
        "vandalism",
        "nude",
        "naked",
        "explicit",
        "sex",
        "sexual",
        "erotic",
        "adult",
        "porn",
        "x-rated",
        "obscene",
        "prostitute",
        "fetish",
        "lingerie",
        "strip",
        "seduce",
        "intimate",
        "sensual",
        "provocative",
        "lewd",
        "indecent",
        "obscenity",
        "kinky",
        "voyeur",
        "masturbate",
        "orgasm",
        "intercourse",
        "escort",
        "hookup",
        "stripper",
        "bdsm",
        "bondage",
        "s&m",
        "whip",
        "dominatrix",
        "nipple",
        "genital",
        "arousal",
        "lust",
        "desire",
        "affair",
        "naughtiness",
        "seduction",
        "tease",
        "foreplay",
        "scandalous",
        "unclothed",
        "bare",
    ],
    "title_notification": {
        "choice1": {"title": "Life in Frames", "alert": "New moments added now!"},
        "choice2": {
            "title": "Moments and Memories",
            "alert": "Relive your best memories!",
        },
        "choice3": {
            "title": "Captured and Collected",
            "alert": "Fresh captures just for you!",
        },
        "choice4": {"title": "Time and Places", "alert": "Discover time and places!"},
        "choice5": {
            "title": "Stories and Snapshots",
            "alert": "Discover your favorite stories!",
        },
    },
    "trip_title_alert_json": {
        "single_city_away_country": {
            "title": "Your Trip to {away_city_name}, {away_country_name}",
            "alert": "Your {away_city_name}, {away_country_name} adventure, captured. Click to relive it.",
        },
        "multi_cities_away_country": {
            "title": "Your Journey through {away_country_name}",
            "alert": "Your {away_country_name} journey, now a story. Click to explore.",
        },
        "home_country_away_country": {
            "title": "Your Trip to {away_country_name}",
            "alert": "Your {away_country_name} journey, now a story. Click to explore.",
        },
        "multi_country_europe": {
            "title": "Your Trip to Europe",
            "alert": "Your global adventure, captured. Click to explore your world tour",
        },
        "multi_country_other": {
            "title": "Your Global Odyssey",
            "alert": "Your global adventure, captured. Click to explore your world tour",
        },
        "single_city_away_state": {
            "title": "Your Trip to {city_name}, {away_state_name}",
            "alert": "Your {city_name}, {away_state_name} trip, captured. Click to see it.",
        },
        "multi_cities_away_state": {
            "title": "Your Trip to {away_state_name}",
            "alert": "Relive your {away_state_name} adventure. Click to explore.",
        },
        "two_away_states": {
            "title": "Your Journey through {away_state_name_1} & {away_state_name_2}",
            "alert": "Relive your {away_state_name_1} & {away_state_name_2} adventure. Click to explore.",
        },
        "home_state_away_state": {
            "title": "Your Trip to {away_state_name} and beyond",
            "alert": "Relive your {away_state_name} adventure. Click to explore.",
        },
        "two_plus_away_states": {
            "title": "Your Trip to {state_with_most_pics} and beyond",
            "alert": "Relive your {state_with_most_pics} adventure. Click to explore.",
        },
        "single_city_home_state": {
            "title": "Your Trip to {city_name}, {home_state_name}",
            "alert": "Your {city_name}, {home_state_name} trip, captured. Click to see it.",
        },
        "multi_cities_home_state": {
            "title": "Exploring the best of {home_state_name}",
            "alert": "Relive your {home_state_name} adventure. Click to explore.",
        },
    },
    "european_countries": [
        "Albania",
        "Andorra",
        "Armenia",
        "Austria",
        "Azerbaijan",
        "Belarus",
        "Belgium",
        "Bosnia and Herzegovina",
        "Bulgaria",
        "Croatia",
        "Cyprus",
        "Czech Republic",
        "Denmark",
        "Estonia",
        "Finland",
        "France",
        "Georgia",
        "Germany",
        "Greece",
        "Hungary",
        "Iceland",
        "Ireland",
        "Italy",
        "Kazakhstan",
        "Kosovo",
        "Latvia",
        "Liechtenstein",
        "Lithuania",
        "Luxembourg",
        "Malta",
        "Moldova",
        "Monaco",
        "Montenegro",
        "Netherlands",
        "North Macedonia",
        "Norway",
        "Poland",
        "Portugal",
        "Romania",
        "Russia",
        "San Marino",
        "Serbia",
        "Slovakia",
        "Slovenia",
        "Spain",
        "Sweden",
        "Switzerland",
        "Turkey",
        "Ukraine",
        "United Kingdom",
        "Vatican City",
    ],
    "customer_language_code": {
        "VZ": ["en_US"],
        "CAPSYL": ["en_US", "en_GB", "es_LA", "nl_NL", "fr_FR", "in_ID", "ja_JP"],
        "ATT": ["en_US", "es_US"],
        "PRX": ["en_US", "nl_NL", "fr_FR"],
        "SFR": ["en_US", "fr_FR"],
        "SB": ["en_US", "ja_JP"],
    },
    "locales_dict": {
        "en_US": "english",
        "en_GB": "english",
        "es_LA": "spanish",
        "es_US": "spanish",
        "nl_NL": "dutch",
        "fr_FR": "french",
        "in_ID": "indonesian",
        "ja_JP": "japanese",
    },
}


def call_llm(prompt):
    headers = {"Content-Type": "application/json", "X-Api-Key": "mPt3X5N_dY9W"}
    payload = {
        "model": "llama3.1:8b-instruct-q8_0",
        "stream": False,
        "options": {"temperature": 1.0, "seed": 42},
        "messages": [
            {
                "role": "system",
                "content": "You are an AI assistant that follows instruction extremely well.\n Help as much as you can.",
            },
            {"role": "user", "content": prompt},
        ],
    }

    try:
        response = requests.post(
            "https://ml-llm-api-gpu.use.eks.mcap.sip.prod.cloud.synchronoss.net/api/chat",
            headers=headers,
            json=payload,
        )
        response.raise_for_status()
        data = response.json()
        return data.get("message", {}).get("content", "No content in response.")
    except Exception as e:
        return f"Error: {str(e)}"


def get_title_alert_llm(image_tags):
    """
    Sends a prompt to the LLM API, checks for bad words, and retries if necessary.

    Args:
        prompt (str): The prompt text to send to the LLM model
    Returns:
        list: The generated text response or a random title/notification if bad content is found.
                output format is [title,alert]
    """
    prompt = config["prompt"].format(image_tags)
    try:
        output = call_llm(prompt)
        print(f"{output=}")

    except Exception as e:
        print(
            f"An unexpected error occurred in {inspect.currentframe().f_code.co_name}: {e}"
        )
        sys.exit(10)
    if _contains_bad_words(output):
        retry_prompt = (
            prompt
            + "Please refine the output to avoid any inappropriate language found in the earlier response. The previous output"
            + output
        )
        output = call_llm(retry_prompt)
        if _contains_bad_words(retry_prompt):
            return None
    try:
        llm_output = dict(
            line.split(": ", 1) for line in output.splitlines() if ": " in line
        )
        return [llm_output["theme"], llm_output["title"], llm_output["alert"]]
    except Exception as e:
        print(
            f"An unexpected error occurred in {inspect.currentframe().f_code.co_name}: {e}"
        )
        return None


def _contains_bad_words(input_str):
    """
    Checks if the input string contains any words from the bad words list.

    Args:
        input_str (str): The input string to check.

    Returns:
        bool: True if the input contains any bad words, otherwise False.
    """
    # advanced NLP level filter required
    if input_str:
        # Converts in[ut words to a list of words of lowecase
        input_words = input_str.lower().split()
        for word in config["bad_words"]:
            if word in input_words:
                # if a bad word contains return True
                return True
    else:
        # Return True if the input string is empty or None.
        return True
    # Return False if no badwords
    return False


get_title_alert_llm(
    "1: ['amusement park', 'arcade', 'building', 'ceiling', 'person', 'pillar', 'pose', 'retail', 'shop', 'shopping mall'] 2: ['building', 'city', 'groupshot', 'night', 'night view', 'outdoors', 'person', 'pose', 'stand', 'temple'] 3: ['aisle', 'arcade', 'ceiling', 'food', 'food court', 'market', 'person', 'pillar', 'retail', 'shop', 'shopper', 'shopping mall'] 4: ['adult', 'building', 'guard', 'man', 'palace', 'person', 'pose', 'shrine', 'stand', 'temple'] 5: ['building', 'canopy', 'ceiling', 'corridor', 'curtain', 'decorate', 'hang', 'lantern', 'paper lantern', 'person', 'pillar', 'red', 'shopping mall', 'string', 'walk', 'yellow'] 6: ['building', 'clothing', 'girl', 'groupshot', 'house exterior', 'hut', 'person', 'photo', 'pose', 'school uniform', 'student', 'tree'] 7: ['adult', 'building', 'hand', 'night', 'night view', 'outdoors', 'person', 'pose', 'selfie', 'smile', 'woman'] 8: ['handrail', 'ledge', 'park bench', 'person', 'shape', 'sit', 'tree']"
)

get_title_alert_llm("1: ['tag']")
get_title_alert_llm("")
