def keyword_segmentation(user_query, marketing_keywords_dictionary):
    """
    Generates all valid keyword sentences from a continuous search string.

    Parameters:
        user_query (str): Continuous search string
        marketing_keywords_dictionary (list): List of valid keywords

    Returns:
        list: All possible valid keyword sentences
    """
    word_set = set(marketing_keywords_dictionary)
    memo = {}

    def backtrack(start_index):
        """
        Recursive helper to return all valid segmentations
        starting from start_index.
        """
        if start_index == len(user_query):
            return [""]

        if start_index in memo:
            return memo[start_index]

        result = []

        for end_index in range(start_index + 1, len(user_query) + 1):
            word = user_query[start_index:end_index]
            if word in word_set:
                sub_sentences = backtrack(end_index)
                for sentence in sub_sentences:
                    if sentence:
                        result.append(word + " " + sentence)
                    else:
                        result.append(word)

        memo[start_index] = result
        return result

    return backtrack(0)


# -------------------------
# Testing and Validation
# -------------------------
def run_tests():
    test_cases = [
        {
            "input": {
                "user_query": "nepaltrekkingguide",
                "dictionary": ["nepal", "trekking", "guide", "nepaltrekking"]
            },
            "expected": ["nepal trekking guide", "nepaltrekking guide"],
            "description": "Two possible segmentations using individual keywords or combined 'nepaltrekking'."
        },
        {
            "input": {
                "user_query": "visitkathmandunepal",
                "dictionary": ["visit", "kathmandu", "nepal", "visitkathmandu", "kathmandunepal"]
            },
            "expected": [
                "visit kathmandu nepal",
                "visitkathmandu nepal",
                "visit kathmandunepal"
            ],
            "description": "Three valid segmentations combining keywords differently."
        },
        {
            "input": {
                "user_query": "everesthikingtrail",
                "dictionary": ["everest", "hiking", "trek"]
            },
            "expected": [],
            "description": "No valid segmentation because 'trail' is missing from dictionary."
        }
    ]

    for idx, test in enumerate(test_cases, 1):
        result = keyword_segmentation(
            test["input"]["user_query"], 
            test["input"]["dictionary"]
        )
        # Printing in the desired format
        if idx == 3:  # To label this as Edge Case
            print(f"Edge Case\n")
        else:
            print(f"Test Case {idx}\n")
        
        print(f"Input:\n\n{test['input']}\n")
        print(f"Output:\n\n{result}\n")
        print(f"{test['description']}\n")
        print("-" * 50)  # Separator for readability

# Run the tests
run_tests()