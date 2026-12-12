"""Place the daily contribution animation in the sky above the portfolio city."""

from base64 import b64encode
from pathlib import Path
from xml.etree import ElementTree as ET

SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)


def skyline(graph: Path, artwork: Path) -> ET.ElementTree:
    calendar = ET.parse(graph).getroot()
    if calendar.tag != f"{{{SVG}}}svg" or "viewBox" not in calendar.attrib:
        raise ValueError("Expected a contribution SVG with a viewBox")

    scene = ET.Element(f"{{{SVG}}}svg", viewBox="0 0 1920 702", width="1920", height="702")
    ET.SubElement(scene, "title").text = "A year of GitHub contributions above the city"
    ET.SubElement(scene, "style").text = """
        .c { stroke: none !important }
        .u { display: none }
        @media (prefers-reduced-motion: reduce) {
            .s { display: none }
            .c { animation: none !important }
        }
    """
    frame = ET.SubElement(scene, "clipPath", id="frame")
    ET.SubElement(frame, "rect", width="1920", height="702", rx="32")
    layer = ET.SubElement(scene, "g", {"clip-path": "url(#frame)"})
    image = b64encode(artwork.read_bytes()).decode("ascii")
    ET.SubElement(layer, "image", width="1920", height="819", y="-64",
                  href=f"data:image/webp;base64,{image}")

    # Keep the grid and snake in their original coordinate system.
    calendar.attrib.update(x="42", y="25", width="880", height="192")
    layer.append(calendar)
    return ET.ElementTree(scene)


if __name__ == "__main__":
    source = Path(__file__).resolve().parents[1] / "assets" / "night.webp"
    skyline(Path("dist/github-snake.svg"), source).write("dist/skyline.svg", encoding="utf-8")
