import random

from app.services.question_bank.qb_basic import SKILL_QUESTION_BANK_BASIC
from app.services.question_bank.qb_adv import SKILL_QUESTION_BANK_ADV


def merge_banks():

    merged = {}

    for bank in [SKILL_QUESTION_BANK_BASIC, SKILL_QUESTION_BANK_ADV]:

        for skill, questions in bank.items():

            if skill not in merged:
                merged[skill] = []

            merged[skill].extend(questions)

    return merged


QUESTION_BANK = merge_banks()


def get_questions_for_skills(skills, n=5):

    pool = []

    for skill in skills:

        if skill in QUESTION_BANK:
            pool.extend(QUESTION_BANK[skill])

    if len(pool) == 0:
        return []

    return random.sample(pool, min(n, len(pool)))