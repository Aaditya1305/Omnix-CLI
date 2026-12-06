import unittest
from collections import Counter

from update_contributors import UPDATE_BRANCH, contributor_counts, render_contributors

REPOSITORY = "bibek200620/Omnix-CLI"


def pull(number, login, *, merged=True, author_type="User", branch="feature", repo=None):
    return {
        "number": number,
        "merged_at": "2026-12-06T00:00:00Z" if merged else None,
        "user": {"login": login, "type": author_type} if login is not None else None,
        "head": {"ref": branch, "repo": {"full_name": repo} if repo else None},
    }


class ContributorCreditsTest(unittest.TestCase):
    def test_new_and_returning_authors_get_one_credit_per_merged_pr(self):
        first = pull(1, "Example")
        pulls = [first, pull(2, "new-contributor"), first, pull(3, "example")]

        counts = contributor_counts(pulls, REPOSITORY)

        self.assertEqual(counts, Counter({"example": 2, "new-contributor": 1}))
        self.assertEqual(counts, contributor_counts(reversed(pulls), REPOSITORY))

    def test_excludes_unmerged_prs_bots_owner_and_credit_updates(self):
        pulls = [
            pull(1, "example", merged=False),
            pull(2, "BIBEK200620"),
            pull(3, "bibek200619"),
            pull(4, "dependabot[bot]", author_type="Bot"),
            pull(5, None),
            pull(6, "maintainer", branch=UPDATE_BRANCH, repo=REPOSITORY),
            pull(7, "legitimate", branch=UPDATE_BRANCH, repo="legitimate/Omnix-CLI"),
        ]

        self.assertEqual(contributor_counts(pulls, REPOSITORY), Counter({"legitimate": 1}))

    def test_markdown_links_and_orders_contributors(self):
        markdown = render_contributors(Counter({"beta": 1, "alpha": 1, "repeat": 3}))

        self.assertEqual(
            markdown.splitlines()[-3:],
            [
                "| [@repeat](https://github.com/repeat) | 3 |",
                "| [@alpha](https://github.com/alpha) | 1 |",
                "| [@beta](https://github.com/beta) | 1 |",
            ],
        )


if __name__ == "__main__":
    unittest.main()
