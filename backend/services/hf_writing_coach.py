import os
import json
from openai import OpenAI
from typing import Dict, Any

class HFWritingCoach:
    def __init__(self):
        self.client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=os.environ.get("HF_TOKEN"),
        )
        self.model = "zai-org/GLM-4.7-Flash:zai-org"

    def analyze_writing(self, text: str) -> Dict[str, Any]:
        """
        Analyze writing for clarity, tone, grammar, and provide AI-native feedback
        """
        feedback_prompt = f"""Analyze the following text and provide detailed feedback on:
1. Clarity: Is the writing clear and easy to understand? (1-10)
2. Tone: Is the tone appropriate and engaging? (1-10)
3. Grammar: Are there grammar, spelling, or punctuation issues? (1-10)
4. AI-native twist: Suggest how to leverage AI concepts or make it more compelling

Format your response as JSON with the following structure:
{{
    "clarity": {{"score": <number>, "feedback": "<text>", "suggestions": ["<suggestion1>", "<suggestion2>"]}},
    "tone": {{"score": <number>, "feedback": "<text>", "suggestions": ["<suggestion1>", "<suggestion2>"]}},
    "grammar": {{"score": <number>, "feedback": "<text>", "suggestions": ["<suggestion1>", "<suggestion2>"]}},
    "ai_native": {{"score": <number>, "feedback": "<text>", "suggestions": ["<suggestion1>", "<suggestion2>"]}},
    "overall_score": <average_score>,
    "summary": "<brief_summary>"
}}

Text to analyze:
{text}"""

        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": feedback_prompt
                    }
                ],
                temperature=0.7,
                max_tokens=1000,
            )
            
            response_text = completion.choices[0].message.content
            
            # Parse JSON response
            try:
                feedback = json.loads(response_text)
            except json.JSONDecodeError:
                # If JSON parsing fails, extract JSON from response
                start_idx = response_text.find('{')
                end_idx = response_text.rfind('}') + 1
                if start_idx != -1 and end_idx > start_idx:
                    feedback = json.loads(response_text[start_idx:end_idx])
                else:
                    feedback = self._create_error_response(response_text)
            
            return feedback
        
        except Exception as e:
            return {
                "error": str(e),
                "clarity": {"score": 0, "feedback": "Error processing", "suggestions": []},
                "tone": {"score": 0, "feedback": "Error processing", "suggestions": []},
                "grammar": {"score": 0, "feedback": "Error processing", "suggestions": []},
                "ai_native": {"score": 0, "feedback": "Error processing", "suggestions": []},
                "overall_score": 0,
                "summary": "Failed to analyze writing"
            }

    def refine_writing(self, text: str, feedback_area: str) -> Dict[str, Any]:
        """
        Provide iterative refinement suggestions for specific feedback areas
        """
        refine_prompt = f"""Based on the writing provided, give specific, actionable improvements for {feedback_area}.
Provide 3-5 concrete suggestions with examples of how to rewrite specific sentences.

Text:
{text}

Format as JSON:
{{
    "area": "{feedback_area}",
    "suggestions": [
        {{"original": "<original_text>", "improved": "<improved_text>", "explanation": "<why_this_is_better>"}},
        ...
    ],
    "rewritten_text": "<full_rewritten_version>"
}}"""

        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": refine_prompt
                    }
                ],
                temperature=0.8,
                max_tokens=1500,
            )
            
            response_text = completion.choices[0].message.content
            
            try:
                refined = json.loads(response_text)
            except json.JSONDecodeError:
                start_idx = response_text.find('{')
                end_idx = response_text.rfind('}') + 1
                if start_idx != -1 and end_idx > start_idx:
                    refined = json.loads(response_text[start_idx:end_idx])
                else:
                    refined = {"error": response_text}
            
            return refined
        
        except Exception as e:
            return {"error": str(e), "suggestions": []}

    def _create_error_response(self, response_text: str) -> Dict[str, Any]:
        """Create a structured error response when JSON parsing fails"""
        return {
            "clarity": {"score": 5, "feedback": response_text[:200], "suggestions": []},
            "tone": {"score": 5, "feedback": "Unable to parse feedback", "suggestions": []},
            "grammar": {"score": 5, "feedback": "Unable to parse feedback", "suggestions": []},
            "ai_native": {"score": 5, "feedback": "Unable to parse feedback", "suggestions": []},
            "overall_score": 5,
            "summary": "Analysis completed with parsing limitations"
        }
