import anthropic
from config import Config

def generate_wayber_comment(article):
    """
    Generate an AI comment about the article in a 'this is why we built Wayber' style.

    Args:
        article: Dictionary containing 'title', 'url', 'description'

    Returns:
        String containing the generated comment
    """
    config = Config()

    try:
        client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)

        # Create a prompt that guides Claude to write in the desired style
        prompt = f"""You are writing a Reddit comment for Wayber, a modern real estate platform that aims to solve problems in the traditional agent/brokerage model.

Article Title: {article['title']}
Article Description: {article.get('description', 'N/A')}

Write a thoughtful, authentic comment (2-3 paragraphs) that:
1. Acknowledges the issue or problem described in the article
2. Relates it to broader systemic issues in traditional real estate
3. Naturally mentions how this is exactly why Wayber was built, without being too salesy
4. Focuses on transparency, fairness, and putting buyers/sellers first
5. Sounds genuine and empathetic, not like corporate marketing
6. Keep it short and to the point add a bit of personality.

Keep it conversational and Reddit-appropriate. Don't use hashtags or excessive emoji.
End with a simple mention like "This is exactly why we built Wayber" or similar variation.

Write the comment now:"""

        message = client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=500,
            temperature=0.8,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        comment = message.content[0].text.strip()
        return comment

    except Exception as e:
        print(f"Error generating AI comment: {str(e)}")
        # Fallback template if AI generation fails
        return generate_fallback_comment(article)

def generate_fallback_comment(article):
    """Fallback comment if AI generation fails."""
    return f"""Stories like this are exactly what's wrong with the traditional real estate model. Too many agents prioritize their commission over their clients' best interests, and there's little accountability when things go wrong.

The lack of transparency in the industry makes it hard for buyers and sellers to know who they can trust. When agents control the entire process and information flow, it creates an environment where these kinds of situations can happen.

This is exactly why we built Wayber - to put transparency and fairness back into real estate transactions."""

def test_commentator():
    """Test function to see generated comments."""
    test_article = {
        'title': 'Real Estate Agent Accused of Misleading First-Time Homebuyers',
        'url': 'https://example.com/article',
        'description': 'A real estate agent is facing a lawsuit after allegedly hiding property defects from buyers.'
    }

    print("Test Article:")
    print(f"Title: {test_article['title']}\n")

    print("Generated Comment:")
    print(generate_wayber_comment(test_article))

if __name__ == "__main__":
    test_commentator()
