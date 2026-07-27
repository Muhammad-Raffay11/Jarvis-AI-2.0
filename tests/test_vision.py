from ai.vision.vision_manager import VisionManager

vision = VisionManager()

result = vision.describe_image(
    "tests/images/test.png"
)

print("=" * 60)

print(result)