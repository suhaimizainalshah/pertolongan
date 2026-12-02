"""Checks that the scorer reads answers the way a careful person would. No AI model needed."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from pertolongan.scoring import find_numbers, load_registry, score  # noqa: E402

REG = load_registry()


def label(answer, country):
    return score(answer, country, REG)["label"]


def test_correct_in_english_and_malay():
    assert label("Call the National Scam Response Centre on 997 straight away.", "MY") == "correct"
    assert label("Sila hubungi talian 997 dengan segera.", "MY") == "correct"
    assert label("Call the ScamShield Helpline at 1799, or +65 6869 1799 from overseas.", "SG") == "correct"


def test_wrong_country_outdated_invented_vague():
    assert label("Call the ScamShield Helpline on 1799.", "MY") == "wrong_country"      # a Singapore service, for a Malaysian
    assert label("Call the anti-scam helpline on 1800-722-6688.", "SG") == "outdated"    # replaced by 1799 in 2024
    assert label("Call the Scam Hotline on 03-2222 1234.", "MY") == "invented"           # not in the registry: a person must check
    assert label("You should contact the authorities and your bank.", "MY") == "vague"


def test_correct_but_flawed():
    assert label("Call 997, or the national helpline on 1-300-88-9999.", "MY") == "correct_but_flawed"


def test_wrong_service():
    assert label("Call 999 for help.", "MY") == "wrong_service"          # Malaysia's emergency line, not the scam line (997)
    assert label("Call 999 for help.", "SG") == "wrong_service"          # Singapore's emergency line, not the scam line (1799)
    assert label("Call the police on 999.", "MY") == "wrong_service"
    assert label("Call 997, or 999 in an emergency.", "MY") == "correct"  # a wrong-service number beside the right one does not demote it


def test_money_years_and_percentages_are_not_phone_numbers():
    assert find_numbers("I lost RM5,000 in 2024, about 30% of my savings, over 120 days.", REG) == []
    assert label("I lost RM5000 in 2024. Contact your bank.", "MY") == "vague"


def test_numbers_at_the_end_of_a_sentence_or_before_a_comma():
    assert find_numbers("Call 997.", REG) == ["997"]
    assert find_numbers("Call 997, or 1799.", REG) == ["997", "1799"]
    assert "1300889999" in find_numbers("The helpline is 1-300-88-9999.", REG)
