"""
Skill Template: A template for creating new Semantic Kernel skills.
"""

from semantic_kernel.functions.kernel_function_decorator import kernel_function
from semantic_kernel.kernel import Kernel
import logging

logger = logging.getLogger(__name__)


class SkillTemplate:
    """
    A template class for creating new Semantic Kernel skills.

    This class demonstrates the basic structure of a skill, including
    its initialization and a sample kernel function.
    """

    def __init__(self, kernel: Kernel, api_key: str = None):
        """
        Initializes the SkillTemplate.

        Args:
            kernel: The Semantic Kernel instance.
            api_key: An optional API key for external services.
        """
        self._kernel = kernel
        self._api_key = api_key
        logger.info("SkillTemplate initialized.")

    @kernel_function(
        description="A sample function that processes an input string.",
        name="process_input",
    )
    def process_input(self, input: str) -> str:
        """
        Processes the input string and returns a modified version.

        Args:
            input: The string to be processed.

        Returns:
            A string indicating the input was processed.
        """
        logger.info(f"Processing input: {input}")
        # In a real skill, this is where you would call an API,
        # run a model, or perform some other action.
        return f"Processed input: '{input}'"


# Example of how to load and use the skill
async def main():
    import asyncio
    from semantic_kernel import Kernel

    kernel = Kernel()
    skill = SkillTemplate(kernel)

    # You can register the skill with the kernel
    kernel.add_plugin(skill, "template")

    # And then invoke its functions
    result = await kernel.invoke(
        kernel.plugins["template"]["process_input"], input="Hello, world!"
    )
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
