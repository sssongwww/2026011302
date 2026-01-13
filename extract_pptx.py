from pptx import Presentation
import json

pptx_file = "주식회사오르방_홍보제안서(jw메리어트호텔)1.pptx"

try:
    prs = Presentation(pptx_file)

    slides_content = []

    for i, slide in enumerate(prs.slides):
        slide_data = {
            "slide_number": i + 1,
            "texts": []
        }

        for shape in slide.shapes:
            if hasattr(shape, "text"):
                if shape.text.strip():
                    slide_data["texts"].append(shape.text)

        slides_content.append(slide_data)

    # Print the content
    for slide in slides_content:
        print(f"\n{'='*50}")
        print(f"Slide {slide['slide_number']}")
        print(f"{'='*50}")
        for text in slide['texts']:
            print(text)
            print("-" * 30)

    # Save to JSON
    with open("pptx_content.json", "w", encoding="utf-8") as f:
        json.dump(slides_content, f, ensure_ascii=False, indent=2)

    print("\n\nContent saved to pptx_content.json")

except Exception as e:
    print(f"Error: {e}")
    print("\nTrying to install python-pptx...")
    import subprocess
    subprocess.run(["pip", "install", "python-pptx"])
