from src.states.blogstate import BlogState, Blog
from langchain_core.messages import SystemMessage, HumanMessage

class BlogNode:
    """
    A class to represent the blog node
    """

    def __init__(self,llm):
        self.llm = llm

    def title_creation(self,state:BlogState):
        """
        create the title for the blog
        """

        if "topic" in state and state["topic"]:
            prompt="""
                You are an expert blog content writer. User Markdown formatting. Generate a blog title for the {topic}. This title should be creative and SEO friendly.
                """
            system_message = prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)
            return {"blog":{"title":response.content}}

    def content_generation(self,state:BlogState):
        if "topic" in state and state["topic"]:
            system_prompt = """
            You are expert blog writer. User Markdown formatting. Generate a detailed blog content with detailed breakdown for the topic {topic}
            """
            system_message = system_prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)
            return {"blog":{"title":state['blog']['title'], "content":response.content}}



    def translation(self, state: BlogState):
        """
        Translate the content to the specified language.
        """

        translation_prompt = """
        Translate the following blog content into {current_language}.

        Instructions:
        - Maintain the original tone, style, and formatting.
        - Adapt cultural references and idioms appropriately.
        - Return only the translated content.

        ORIGINAL CONTENT:
        {blog_content}
        """

        blog_content = state["blog"]["content"]

        messages = [
            HumanMessage(
                content=translation_prompt.format(
                    current_language=state["current_language"],
                    blog_content=blog_content
                )
            )
        ]

        response = self.llm.invoke(messages)

        return {
            "blog": {
                "title": state["blog"]["title"],
                "content": response.content
            }
        }


    def route(self, state:BlogState):
        return {"current_language":state['current_language']}

    def route_decision(self,state:BlogState):
        """
        Route the content to the respective translation function.
        """
        if state["current_language"] == "hindi":
            return "hindi"
        elif state["current_language"] == "french":
            return "french"
        else:
            return state["current_language"]
        